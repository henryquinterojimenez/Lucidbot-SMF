-- =====================================================================================
-- BORRADOR SIN EJECUTAR, NO VALIDADO CONTRA UN SERVIDOR.
-- Cliente: mi-futuro. Fecha: 2026-12-01. Acompana a diseno.md (secciones 1 a 7).
-- Objetivo: PostgreSQL 15 o superior (security_invoker en vistas, MERGE no se usa).
-- Reglas del repositorio que este archivo respeta (AGENTS.md):
--   * una base por cliente (aislamiento, 2.1); nada de otro cliente entra aqui;
--   * ningun secreto en el archivo: las contrasenas y la clave de huellas las pone una persona
--     con variables MIFUTURO_PG_* y MIFUTURO_HMAC_PEPPER (2.6);
--   * datos de prueba solo sinteticos (4); este archivo no trae datos.
-- Convenciones: marcas de tiempo en timestamptz (se muestran en America/Bogota);
--   fechas AAAA-MM-DD; identificadores en minusculas con guion bajo.
-- Etiquetas de estado en comentarios: [D] documentado, [C] comprobado, [I] inferido, [P] por comprobar.
-- =====================================================================================

create extension if not exists pgcrypto;   -- hmac()
create extension if not exists pg_trgm;    -- similitud de nombres de producto
create extension if not exists unaccent;

create schema if not exists core;    -- datos del negocio
create schema if not exists api;     -- funciones que llama el bot (unica puerta de entrada y de lectura)
create schema if not exists etl;     -- cargas desde SIESA y mantenimiento
create schema if not exists tablero; -- vistas del tablero (security_invoker)
create schema if not exists bi;      -- vistas analiticas SIN datos personales directos
create schema if not exists audit;   -- auditoria de cambios y de accesos

-- -------------------------------------------------------------------------------------
-- 0. Utilidades
-- -------------------------------------------------------------------------------------

-- Parametros editables por el administrador (umbrales de alertas y reglas comerciales).
create table core.parametros (
  clave        text primary key,
  valor        text not null,
  descripcion  text,
  estado       text not null default 'propuesto' check (estado in ('propuesto','confirmado')),
  actualizado_en timestamptz not null default now()
);
insert into core.parametros (clave, valor, descripcion) values
  ('umbral_toma_min',        '15',  'Minutos sin tomar un traspaso antes de marcarlo en rojo (A1 del diseno de autoauditoria, 7.3)'),
  ('umbral_respuesta_min',   '30',  'Minutos de una conversacion asignada sin respuesta humana antes de marcarla'),
  ('recurrente_n_compras',   '2',   'reglas-comerciales.md: recurrente = N compras verificadas'),
  ('recurrente_ventana_dias','90',  'reglas-comerciales.md: ventana de recurrencia'),
  ('inactivo_dias',          '60',  'reglas-comerciales.md: inactivo = D dias sin compra'),
  ('frecuentes_ventana_dias','180', 'Ventana para contar productos habituales (resuelve D-G6, regla de olvido)'),
  ('frecuentes_max',         '10',  'Maximo de productos en la lista de habituales'),
  ('retencion_pedidos_sin_permiso_dias', '90',  'Pedidos de quien no dio permiso de guardar: dias antes de desidentificar'),
  ('retencion_pedidos_con_permiso_meses','24',  'Pedidos de quien dio permiso: meses sin actividad antes de desidentificar'),
  ('retencion_eventos_meses','13',  'Eventos de atencion con contacto: meses antes de desidentificar')
on conflict do nothing;

-- Huella (HMAC-SHA256) con clave propia del cliente. La clave NO esta en este archivo: se fija con
--   alter database <bd> set botops.pepper = '<valor de MIFUTURO_HMAC_PEPPER>';   (lo hace una persona)
-- Alternativa a evaluar: Vault del proveedor.
create or replace function core.huella(t text) returns bytea
language sql stable security definer set search_path = pg_catalog, public, extensions as $$
  select case when t is null or btrim(t) = '' then null
              else hmac(convert_to(btrim(t), 'UTF8'),
                        convert_to(current_setting('botops.pepper'), 'UTF8'), 'sha256') end
$$;

-- Normaliza el nombre de un producto para compararlo: minusculas, sin tildes, sin parentesis,
-- sin signos, un espacio entre palabras y plurales simples (galletas -> galleta).
-- Se declara IMMUTABLE para poder indexarla (unaccent es STABLE de fabrica): practica comun, valida mientras
-- el diccionario de unaccent no cambie. [P: comprobar en el servidor elegido]
create or replace function core.normalizar(t text) returns text
language sql immutable as $$
  select btrim(regexp_replace(
           regexp_replace(
             regexp_replace(lower(unaccent(coalesce(t, ''))), '\([^)]*\)', ' ', 'g'),
             '[^a-z0-9 ]+', ' ', 'g'),
           '\s+', ' ', 'g'))
$$;

create or replace function core.singular(t text) returns text
language sql immutable as $$
  select regexp_replace(t, '(\w{3,})s\y', '\1', 'g')
$$;

-- -------------------------------------------------------------------------------------
-- 1. Catalogos
-- -------------------------------------------------------------------------------------
create table core.sedes (
  sede_id     text primary key,                 -- codigo de SIESA o el nombre de la sede en LucidBot [P: codigos reales]
  nombre      text not null,
  activa      boolean not null default true
);

create table core.categorias (
  categoria_id  serial primary key,
  nombre        text not null unique,
  bot_categoria text,                           -- una de bot_categorias de LucidBot (mercado, carnes, frutas, ...); null = (otra)
  sensible      boolean not null default false  -- si true, nunca entra en listas de habituales ni en ofertas (RG-05)
);

create table core.productos (
  producto_id     bigserial primary key,
  siesa_item_id   text unique,                  -- null si lo creo una persona
  ean             text,
  nombre_canonico text not null,
  marca           text,
  categoria_id    int references core.categorias,
  unidad_base     text,
  activo          boolean not null default true,
  origen          text not null default 'siesa' check (origen in ('siesa','manual')),
  actualizado_en  timestamptz not null default now()
);
create index productos_nombre_trgm on core.productos using gin (core.singular(core.normalizar(nombre_canonico)) gin_trgm_ops);
create index productos_ean on core.productos (ean) where ean is not null;

-- Como se escribe un producto en el chat -> que producto es. Se aprende cuando una persona confirma.
create table core.producto_alias (
  alias_norm   text primary key,                -- core.singular(core.normalizar(texto))
  producto_id  bigint not null references core.productos on delete cascade,
  origen       text not null default 'asesor' check (origen in ('siesa','asesor','auto')),
  veces        int not null default 1,
  creado_en    timestamptz not null default now()
);

-- Texto que marca una linea como sensible (medicamentos, intimos, tabaco, licor...). Lista editable por el administrador.
-- Complementa a categorias.sensible y a bot_categorias_sensibles de LucidBot (decision 5 / P3 del diseno de gustos).
create table core.terminos_sensibles (
  patron  text primary key,                     -- expresion regular sobre el nombre normalizado
  motivo  text
);

-- -------------------------------------------------------------------------------------
-- 2. Personas
-- -------------------------------------------------------------------------------------
create table core.asesores (
  asesor_id    serial primary key,
  lb_admin_id  text unique,                     -- id de administrador en LucidBot [P: si algun flujo o la API lo entrega]
  nombre       text not null,                   -- dato laboral: solo lo ve el administrador (RLS)
  rol          text not null check (rol in ('vendedora','asesor','administrador')),
  activo       boolean not null default true,
  usuario_app  text unique                      -- identidad en el tablero (correo de la cuenta corporativa)
);

-- Cliente = contacto de LucidBot. Minimo de datos personales: sin documento, correo, direccion ni fecha de nacimiento.
create table core.clientes (
  cliente_id     bigserial primary key,
  cuenta_lb      int  not null default 1207246,
  contacto_lb    text not null,                 -- id de contacto de LucidBot [P: variable del flujo que lo entrega]
  nombre_pila    text,                          -- opcional, para saludar y encontrar en el tablero
  telefono_hmac  bytea,                         -- huella, no el numero; solo para cruzar con SIESA. Opcional (decision D-04)
  canal          text,
  tipo_cliente   text not null default 'sin_clasificar' check (tipo_cliente in ('hogar','negocio','mayorista','sin_clasificar')),
  sede_preferida text references core.sedes,
  trato          text check (trato in ('usted','tu')),
  origen_primer_contacto text,                  -- origen del anuncio (CAM-05), si LucidBot lo entrega
  estado         text not null default 'activo' check (estado in ('activo','baja','borrado')),
  creado_en      timestamptz not null default now(),
  ultima_actividad timestamptz not null default now(),
  unique (cuenta_lb, contacto_lb)
);
create index clientes_telefono on core.clientes (telefono_hmac) where telefono_hmac is not null;
create index clientes_nombre_trgm on core.clientes using gin (lower(nombre_pila) gin_trgm_ops);

-- Permisos de datos (Ley 1581 de 2012). Estado actual por cliente y tipo; el historial es aparte y no se edita.
create table core.permisos_datos (
  cliente_id     bigint not null references core.clientes on delete cascade,
  tipo           text   not null check (tipo in ('guardar_pedido','ofertas')),
  estado         text   not null check (estado in ('si','no','sin_respuesta')),
  fecha          timestamptz not null,
  origen         text   not null,               -- flujo o canal: 'BVA-RESPUESTA-PREGUNTA', 'bienvenida', 'tablero:<usuario>'
  texto_version  text,                          -- version del mensaje mostrado, p. ej. 'M-GUARDAR-LISTA@2026-12-01'
  baja_en        timestamptz,                   -- cuando pidio no recibir mas ofertas o borrar datos
  primary key (cliente_id, tipo)
);

create table core.permisos_historial (
  id             bigserial primary key,
  cliente_id     bigint not null references core.clientes,
  tipo           text not null,
  estado         text not null,
  fecha          timestamptz not null,
  origen         text not null,
  texto_version  text,
  evento_uid     text unique,                   -- idempotencia
  registrado_en  timestamptz not null default now()
);

create table core.solicitudes_titular (
  solicitud_id   bigserial primary key,
  cliente_id     bigint not null references core.clientes,
  tipo           text not null check (tipo in ('baja_ofertas','supresion','consulta','rectificacion')),
  recibida_en    timestamptz not null default now(),
  plazo_hasta    timestamptz not null,          -- a confirmar con el responsable del tratamiento (la ley fija dias habiles)
  estado         text not null default 'pendiente' check (estado in ('pendiente','en_proceso','resuelta','rechazada')),
  resuelta_en    timestamptz,
  resuelta_por   text,
  nota           text,
  evento_uid     text unique
);
create index solicitudes_pendientes on core.solicitudes_titular (plazo_hasta) where estado in ('pendiente','en_proceso');

-- -------------------------------------------------------------------------------------
-- 3. Atencion (conversaciones y eventos)
-- -------------------------------------------------------------------------------------
create table core.conversaciones (
  conversacion_uid     text primary key,        -- cuenta:contacto:inicio, lo arma el flujo (campo bva_conv_inicio) [P: campo aun no construido]
  cliente_id           bigint references core.clientes,   -- se desvincula en la retencion
  canal                text,
  iniciada_en          timestamptz,
  estado               text not null default 'bot'
                       check (estado in ('bot','pendiente_toma','pendiente_apertura','con_asesor','cerrada')),
  fuera_de_horario     boolean not null default false,    -- lo decide el flujo (bva_modo = fuera); la base no recalcula horarios
  traspaso_en          timestamptz,             -- paso a una persona (PASO-ASESOR o pendiente de apertura)
  asignada_en          timestamptz,             -- primera asignacion a una persona (evento 'asignacion' o 'toma') [P: la asignacion manual de la bandeja no emite evento]
  toma_en              timestamptz,             -- BVA-TOMAR
  primera_respuesta_en timestamptz,             -- primera respuesta humana real [P: solo si GET /inbox/admins/replies lo permite]
  cerrada_en           timestamptz,
  asesor_id            int references core.asesores,
  etapa                text,                    -- bva_etapa_pedido
  actualizada_en       timestamptz not null default now()
);
create index conv_estado on core.conversaciones (estado, traspaso_en) where estado <> 'cerrada';
create index conv_asesor on core.conversaciones (asesor_id, toma_en desc);
create index conv_cliente on core.conversaciones (cliente_id, iniciada_en desc);

create table core.eventos_atencion (
  evento_id      bigserial primary key,
  evento_uid     text not null unique,          -- idempotencia: el flujo lo arma con conversacion + tipo + ordinal
  conversacion_uid text not null,
  cliente_id     bigint references core.clientes,
  tipo           text not null check (tipo in ('inicio','traspaso','pendiente_apertura','asignacion','toma',
                                               'primera_respuesta','respuesta_humana','etapa','alerta_sin_respuesta',
                                               'cierre','reapertura')),
  ts             timestamptz not null,          -- hora del evento segun el flujo
  recibido_en    timestamptz not null default now(),
  asesor_id      int references core.asesores,
  equipo         text,
  etapa          text,
  detalle        jsonb check (pg_column_size(detalle) < 2048)   -- sin texto de conversaciones ni datos personales
);
create index eventos_conv on core.eventos_atencion (conversacion_uid, ts);
create index eventos_tipo_ts on core.eventos_atencion (tipo, ts desc);

-- -------------------------------------------------------------------------------------
-- 4. Pedidos
-- -------------------------------------------------------------------------------------
create table core.pedidos (
  pedido_id        bigserial primary key,
  pedido_uid       text not null unique,        -- idempotencia: <conversacion_uid>#<n de solicitud> (ver diseno 2.3)
  codigo           text generated always as ('MF-PED-' || pedido_id::text) stored,  -- el que el asesor puede escribir en la factura
  cliente_id       bigint references core.clientes,
  conversacion_uid text,
  solicitado_en    timestamptz not null,
  modalidad        text check (modalidad in ('domicilio','recoger')),
  sede_id          text references core.sedes,
  barrio           text,                        -- zona general, nunca la direccion exacta
  pago             text,
  fuera_de_horario boolean not null default false,
  etapa            text not null default 'solicitado'
                   check (etapa in ('solicitado','revisado','alistando','pago_verificado','listo_recoger',
                                    'con_domiciliario','entregado','dia_siguiente','perdido')),
  etapa_en         timestamptz,
  asesor_id        int references core.asesores,
  origen           text not null default 'bot' check (origen in ('bot','asesor')),
  texto_original   text,                        -- lista tal como llego, con telefonos y correos tachados; se borra al desidentificar
  version          int not null default 1,      -- sube en una solicitud adicional de la misma conversacion
  uso_personalizacion boolean not null default false,  -- true solo con permiso de guardar = si (se recalcula al cambiar el permiso)
  -- compra verificada: SOLO la fija la carga de SIESA, nunca el bot (docs/modelo-comercial.md)
  verificacion     text not null default 'no_verificado' check (verificacion in ('no_verificado','verificado')),
  factura_id       text,
  verificado_en    timestamptz,
  registrado_en    timestamptz not null default now()
);
create index pedidos_codigo on core.pedidos (codigo);
create index pedidos_cliente on core.pedidos (cliente_id, solicitado_en desc);
create index pedidos_fecha on core.pedidos (solicitado_en);
create index pedidos_estado on core.pedidos (etapa) where etapa not in ('entregado','perdido');

create table core.pedido_lineas (
  linea_id        bigserial primary key,
  pedido_id       bigint not null references core.pedidos on delete cascade,
  posicion        int not null,
  texto_original  text not null,
  nombre_texto    text not null,                -- sin cantidad ni unidad
  nombre_norm     text not null,                -- core.singular(core.normalizar(nombre_texto))
  cantidad        numeric(12,3),
  unidad          text,
  cantidad_por_confirmar boolean not null default false,
  producto_id     bigint references core.productos,
  estado_match    text not null default 'pendiente' check (estado_match in ('exacto','confirmado','pendiente','sensible')),
  sensible        boolean not null default false,
  -- clave para contar habituales: producto normalizado si se conoce; si no, el texto normalizado
  clave_producto  text generated always as (coalesce('p' || producto_id::text, 'n:' || nombre_norm)) stored,
  unique (pedido_id, posicion)
);
create index lineas_clave on core.pedido_lineas (clave_producto);
create index lineas_pendientes on core.pedido_lineas (nombre_norm) where estado_match = 'pendiente';
create index lineas_producto on core.pedido_lineas (producto_id) where producto_id is not null;

create table core.pedido_historial (
  id          bigserial primary key,
  pedido_id   bigint not null references core.pedidos on delete cascade,
  version     int not null,
  cambio      text not null,                    -- 'creado','solicitud_adicional','etapa','factura'
  detalle     jsonb,
  en          timestamptz not null default now()
);

-- -------------------------------------------------------------------------------------
-- 5. Promociones
-- -------------------------------------------------------------------------------------
create table core.promociones (
  promo_id       bigserial primary key,
  nombre_interno text not null,
  texto_cliente  varchar(160) not null,         -- el bot lo dice tal cual; sin precios ni afirmaciones de existencia
  alcance        text not null check (alcance in ('producto','categoria','general')),
  vigente_desde  timestamptz not null,
  vigente_hasta  timestamptz not null,          -- obligatoria: la regla 14 descarta promociones sin fecha
  estado         text not null default 'borrador' check (estado in ('borrador','publicada','pausada','archivada')),
  prioridad      int  not null default 100,
  creada_por     text not null default coalesce(nullif(current_setting('app.usuario', true), ''), session_user),
  actualizada_por text,
  creada_en      timestamptz not null default now(),
  actualizada_en timestamptz not null default now(),
  check (vigente_hasta > vigente_desde),
  check (vigente_hasta <= vigente_desde + interval '90 days'),
  check (texto_cliente !~ '[$]' and texto_cliente !~* '\d{3,}')   -- sin precios ni cifras largas
);
create table core.promocion_productos  (promo_id bigint references core.promociones on delete cascade,
                                        producto_id bigint references core.productos, primary key (promo_id, producto_id));
create table core.promocion_categorias (promo_id bigint references core.promociones on delete cascade,
                                        categoria_id int references core.categorias, primary key (promo_id, categoria_id));
create table core.promocion_sedes      (promo_id bigint references core.promociones on delete cascade,
                                        sede_id text references core.sedes, primary key (promo_id, sede_id));  -- sin filas = todas las sedes
create index promos_vigentes on core.promociones (vigente_desde, vigente_hasta) where estado = 'publicada';

-- -------------------------------------------------------------------------------------
-- 6. SIESA (solo lectura en origen; aqui solo copias con huella)
-- -------------------------------------------------------------------------------------
create table core.siesa_terceros (
  tercero_ref    bytea primary key,             -- HMAC del documento, calculado en el servidor de Mi Futuro
  telefono_hmac  bytea,
  tipo_persona   text,
  ciudad         text,
  lista_precios  text,
  es_mayorista   boolean,                       -- regla por confirmar (reglas-comerciales.md)
  siesa_modificado timestamptz,
  cargado_en     timestamptz not null default now()
);
create index terceros_telefono on core.siesa_terceros (telefono_hmac) where telefono_hmac is not null;

create table core.vinculos_cliente_tercero (
  cliente_id     bigint not null references core.clientes on delete cascade,
  tercero_ref    bytea  not null references core.siesa_terceros,
  metodo         text   not null check (metodo in ('telefono','manual','codigo_pedido')),
  confirmado_por text,                          -- null = automatico (solo 'telefono' sin confirmar)
  confirmado_en  timestamptz,
  vigente        boolean not null default true,
  creado_en      timestamptz not null default now(),
  primary key (cliente_id, tercero_ref)
);
create index vinculos_tercero on core.vinculos_cliente_tercero (tercero_ref) where vigente;

create table core.facturas (
  factura_id     text primary key,              -- id de SIESA [P: llave real]
  tipo_documento text,
  fecha_hora     timestamptz not null,
  sede_id        text references core.sedes,
  punto_venta    text,
  tercero_ref    bytea references core.siesa_terceros,  -- null = consumidor final / sin identificar
  subtotal       numeric(14,2),
  descuento      numeric(14,2),
  impuesto       numeric(14,2),
  total          numeric(14,2) not null,
  estado         text not null default 'emitida' check (estado in ('emitida','anulada')),
  forma_pago     text,
  pedido_codigo  text,                          -- 'MF-PED-<n>' leido de observaciones, si el asesor lo escribe [P]
  siesa_modificado timestamptz,
  cargado_en     timestamptz not null default now()
);
create index facturas_fecha on core.facturas (fecha_hora);
create index facturas_tercero on core.facturas (tercero_ref, fecha_hora desc) where tercero_ref is not null;
create index facturas_codigo on core.facturas (pedido_codigo) where pedido_codigo is not null;

create table core.factura_lineas (
  factura_id     text not null references core.facturas on delete cascade,
  linea          int  not null,
  item_id        text not null,
  producto_id    bigint references core.productos,
  cantidad       numeric(14,3) not null,
  precio_unitario numeric(14,2),
  descuento      numeric(14,2),
  impuesto       numeric(14,2),
  total_linea    numeric(14,2) not null,
  primary key (factura_id, linea)
);
create index factura_lineas_producto on core.factura_lineas (producto_id) where producto_id is not null;

create table core.notas_credito (
  nota_id        text primary key,
  factura_id_origen text,
  fecha_hora     timestamptz not null,
  sede_id        text references core.sedes,
  tercero_ref    bytea references core.siesa_terceros,
  total          numeric(14,2) not null,
  siesa_modificado timestamptz
);

-- Cruce factura <-> pedido del bot. Un pedido tiene a lo sumo una factura y al reves.
create table core.atribuciones (
  factura_id   text primary key references core.facturas on delete cascade,
  pedido_id    bigint not null unique references core.pedidos on delete cascade,
  nivel        text not null check (nivel in ('A_codigo','B_probable','C_posible')),
  puntaje      numeric(4,3),
  regla_version text not null,
  calculado_en timestamptz not null default now()
);

-- -------------------------------------------------------------------------------------
-- 7. Control de cargas, recepciones y auditoria
-- -------------------------------------------------------------------------------------
create table etl.cargas (
  carga_id   bigserial primary key,
  fuente     text not null,                     -- nombre de la consulta de SIESA o del trabajo
  desde      date,
  hasta      date,
  filas      int,
  estado     text not null check (estado in ('iniciada','ok','error')),
  error      text,                              -- sin datos personales
  inicio     timestamptz not null default now(),
  fin        timestamptz
);

-- Una fila por llamada del bot: sirve para idempotencia y para ver fallos. Sin el cuerpo de la solicitud.
create table api.recepciones (
  recepcion_id bigserial primary key,
  endpoint     text not null,
  uid          text not null,
  cuerpo_hash  bytea not null,
  resultado    text not null,                   -- 'ok','duplicado','rechazado:<motivo>'
  ms           int,
  recibido_en  timestamptz not null default now(),
  unique (endpoint, uid)
);

create table audit.cambios (
  id        bigserial primary key,
  tabla     text not null,
  pk        text not null,
  accion    text not null check (accion in ('INSERT','UPDATE','DELETE')),
  usuario   text not null,
  antes     jsonb,
  despues   jsonb,
  ts        timestamptz not null default now()
);
create index audit_cambios_tabla on audit.cambios (tabla, pk, ts desc);

create table audit.accesos (                    -- quien vio la ficha de quien (Ley 1581: trazabilidad del acceso)
  id        bigserial primary key,
  usuario   text not null,
  cliente_id bigint not null,
  accion    text not null,                      -- 'ver_ficha','ver_facturas','exportar'
  ts        timestamptz not null default now()
);
create index audit_accesos_usuario on audit.accesos (usuario, ts desc);

create or replace function audit.registrar_cambio() returns trigger
language plpgsql security definer set search_path = pg_catalog, public, extensions as $$
declare v_pk text;
begin
  v_pk := coalesce((to_jsonb(coalesce(new, old)) ->> tg_argv[0]), '?');
  insert into audit.cambios (tabla, pk, accion, usuario, antes, despues)
  values (tg_table_schema || '.' || tg_table_name, v_pk, tg_op,
          coalesce(nullif(current_setting('app.usuario', true), ''), session_user),
          case when tg_op in ('UPDATE','DELETE') then to_jsonb(old) end,
          case when tg_op in ('INSERT','UPDATE') then to_jsonb(new) end);
  return coalesce(new, old);
end $$;

-- Solo anadir. Unica excepcion: la retencion programada (etl.aplicar_retencion) marca la transaccion con botops.retencion = on.
create or replace function audit.bloquear_edicion() returns trigger language plpgsql as $$
begin
  if tg_op = 'DELETE' and current_setting('botops.retencion', true) = 'on' and tg_table_name = 'accesos' then
    return old;
  end if;
  raise exception '% es de solo anadir', tg_table_name;
end $$;
create trigger cambios_solo_anadir before update or delete on audit.cambios
  for each row execute function audit.bloquear_edicion();
create trigger accesos_solo_anadir before update or delete on audit.accesos
  for each row execute function audit.bloquear_edicion();
create trigger permisos_hist_solo_anadir before update or delete on core.permisos_historial
  for each row execute function audit.bloquear_edicion();

-- Auditoria de cambios en lo que edita el equipo.
create trigger aud_promociones after insert or update or delete on core.promociones
  for each row execute function audit.registrar_cambio('promo_id');
create trigger aud_promo_productos after insert or update or delete on core.promocion_productos
  for each row execute function audit.registrar_cambio('promo_id');
create trigger aud_promo_categorias after insert or update or delete on core.promocion_categorias
  for each row execute function audit.registrar_cambio('promo_id');
create trigger aud_promo_sedes after insert or update or delete on core.promocion_sedes
  for each row execute function audit.registrar_cambio('promo_id');
create trigger aud_alias after insert or update or delete on core.producto_alias
  for each row execute function audit.registrar_cambio('alias_norm');
create trigger aud_vinculos after insert or update or delete on core.vinculos_cliente_tercero
  for each row execute function audit.registrar_cambio('cliente_id');
create trigger aud_parametros after insert or update or delete on core.parametros
  for each row execute function audit.registrar_cambio('clave');
create trigger aud_asesores after insert or update or delete on core.asesores
  for each row execute function audit.registrar_cambio('asesor_id');
create trigger aud_sensibles after insert or update or delete on core.terminos_sensibles
  for each row execute function audit.registrar_cambio('patron');

create or replace function core.tocar_actualizada() returns trigger language plpgsql as $$
begin new.actualizada_en := now(); new.actualizada_por := coalesce(nullif(current_setting('app.usuario', true), ''), session_user); return new; end $$;
create trigger promociones_tocar before update on core.promociones
  for each row execute function core.tocar_actualizada();

-- -------------------------------------------------------------------------------------
-- 8. Funciones de la API del bot (unica puerta; el bot no toca tablas)
--    Todas: security definer, search_path fijo, validan el cuerpo y son idempotentes.
-- -------------------------------------------------------------------------------------

-- Texto de habituales: «producto xN (categoria); ...», N = en cuantos pedidos aparecio (misma forma que obs_productos_frecuentes).
create or replace function core.frecuentes_txt(p_cliente bigint) returns text
language sql stable security definer set search_path = pg_catalog, public, extensions as $$
  with par as (
    select (select valor::int from core.parametros where clave = 'frecuentes_ventana_dias') as dias,
           (select valor::int from core.parametros where clave = 'frecuentes_max')          as maxn
  ), ok as (
    select 1 from core.permisos_datos
     where cliente_id = p_cliente and tipo = 'guardar_pedido' and estado = 'si' and baja_en is null
  ), base as (
    select l.clave_producto,
           count(distinct p.pedido_id) as n,
           max(p.solicitado_en)        as ultimo,
           coalesce(max(pr.nombre_canonico), (array_agg(l.nombre_texto order by p.solicitado_en desc))[1]) as nombre,
           coalesce(max(c.bot_categoria), 'otra') as categoria
      from core.pedido_lineas l
      join core.pedidos p      on p.pedido_id = l.pedido_id
      left join core.productos pr on pr.producto_id = l.producto_id
      left join core.categorias c on c.categoria_id = pr.categoria_id
      cross join par
     where exists (select 1 from ok)
       and p.cliente_id = p_cliente
       and p.solicitado_en > now() - make_interval(days => par.dias)
       and not l.sensible and l.estado_match <> 'sensible'
       and coalesce(c.sensible, false) = false
       -- un texto sin producto asociado solo cuenta si parece un nombre de producto corto
       and (l.estado_match in ('exacto','confirmado')
            or (l.nombre_norm ~ '^[a-z ]{3,40}$' and l.nombre_norm !~ '\ydato\y'
                and array_length(string_to_array(l.nombre_norm, ' '), 1) <= 5))
     group by l.clave_producto
    -- y solo si una persona lo confirmo, o si el mismo texto aparece en 2 pedidos distintos (frena comentarios sueltos)
    having bool_or(l.estado_match in ('exacto','confirmado')) or count(distinct p.pedido_id) >= 2
  )
  select coalesce(string_agg(format('%s ×%s (%s)', nombre, n, categoria), '; ' order by n desc, ultimo desc), '')
    from (select * from base order by n desc, ultimo desc limit (select maxn from par)) t
$$;

-- Lectura en vivo: habituales y promociones vigentes del contacto. Nunca lanza error hacia el bot:
-- ante cualquier fallo devuelve ok = false y textos vacios (el flujo conserva el respaldo).
create or replace function api.contexto_cliente(p_contacto text, p_sede text default null) returns jsonb
language plpgsql stable security definer set search_path = pg_catalog, public, extensions as $$
declare
  v_cli      bigint;
  v_ofertas  boolean;
  v_frec     text := '';
  v_promos   text := '';
begin
  select c.cliente_id into v_cli
    from core.clientes c where c.cuenta_lb = 1207246 and c.contacto_lb = p_contacto and c.estado = 'activo';
  if v_cli is null then
    return jsonb_build_object('ok', true, 'fuente', 'bd', 'motivo', 'sin_cliente', 'frecuentes_txt', '', 'promos_txt', '');
  end if;

  v_frec := core.frecuentes_txt(v_cli);

  select exists (select 1 from core.permisos_datos
                  where cliente_id = v_cli and tipo = 'ofertas' and estado = 'si' and baja_en is null)
    into v_ofertas;

  if v_ofertas then
    select coalesce(string_agg(format('%s: %s (vigente hasta %s)', alcance_nombre, texto_cliente,
                                      to_char(vigente_hasta at time zone 'America/Bogota', 'YYYY-MM-DD')),
                               E'\n' order by orden, prioridad), '')
      into v_promos
      from (
        select p.promo_id, p.texto_cliente, p.vigente_hasta, p.prioridad,
               case p.alcance when 'producto' then 1 when 'categoria' then 2 else 3 end as orden,
               case p.alcance
                 when 'producto'  then (select string_agg(pr.nombre_canonico, ', ') from core.promocion_productos pp
                                          join core.productos pr using (producto_id) where pp.promo_id = p.promo_id)
                 when 'categoria' then (select string_agg(c.nombre, ', ') from core.promocion_categorias pc
                                          join core.categorias c using (categoria_id) where pc.promo_id = p.promo_id)
                 else 'general' end as alcance_nombre
          from core.promociones p
         where p.estado = 'publicada' and now() between p.vigente_desde and p.vigente_hasta
           and (not exists (select 1 from core.promocion_sedes s where s.promo_id = p.promo_id)
                or p_sede is null
                or exists (select 1 from core.promocion_sedes s where s.promo_id = p.promo_id and s.sede_id = p_sede))
           and (p.alcance = 'general'
                or (p.alcance = 'producto' and exists (
                      select 1 from core.promocion_productos pp
                       join core.pedido_lineas l on l.producto_id = pp.producto_id
                       join core.pedidos pe on pe.pedido_id = l.pedido_id
                      where pp.promo_id = p.promo_id and pe.cliente_id = v_cli
                        and pe.solicitado_en > now() - interval '180 days' and not l.sensible))
                or (p.alcance = 'categoria' and exists (
                      select 1 from core.promocion_categorias pc
                       join core.productos pr on pr.categoria_id = pc.categoria_id
                       join core.pedido_lineas l on l.producto_id = pr.producto_id
                       join core.pedidos pe on pe.pedido_id = l.pedido_id
                      where pc.promo_id = p.promo_id and pe.cliente_id = v_cli
                        and pe.solicitado_en > now() - interval '180 days' and not l.sensible)))
         order by 5, p.prioridad
         limit 3
      ) q;
  end if;

  return jsonb_build_object('ok', true, 'fuente', 'bd', 'version', 1,
                            'frecuentes_txt', left(v_frec, 400), 'promos_txt', left(v_promos, 600),
                            'generado_en', to_char(now() at time zone 'America/Bogota', 'YYYY-MM-DD"T"HH24:MI:SS'));
exception when others then
  return jsonb_build_object('ok', false, 'fuente', 'bd', 'motivo', 'error_interno', 'frecuentes_txt', '', 'promos_txt', '');
end $$;

-- Cliente: crea o actualiza con el minimo de datos.
create or replace function core.asegurar_cliente(p jsonb) returns bigint
language plpgsql security definer set search_path = pg_catalog, public, extensions as $$
declare v_id bigint;
begin
  insert into core.clientes (contacto_lb, nombre_pila, telefono_hmac, canal, tipo_cliente, sede_preferida, trato)
  values (p ->> 'contacto_lb',
          left(nullif(p ->> 'nombre_pila', ''), 40),
          core.huella(regexp_replace(coalesce(p ->> 'telefono', ''), '\D', '', 'g')),
          left(p ->> 'canal', 20),
          coalesce(nullif(p ->> 'tipo_cliente', ''), 'sin_clasificar'),
          (select sede_id from core.sedes where sede_id = p ->> 'sede'),
          nullif(p ->> 'trato', ''))
  on conflict (cuenta_lb, contacto_lb) do update
     set nombre_pila    = coalesce(excluded.nombre_pila, core.clientes.nombre_pila),
         telefono_hmac  = coalesce(excluded.telefono_hmac, core.clientes.telefono_hmac),
         tipo_cliente   = case when excluded.tipo_cliente = 'sin_clasificar' then core.clientes.tipo_cliente else excluded.tipo_cliente end,
         trato          = coalesce(excluded.trato, core.clientes.trato),
         ultima_actividad = now()
  returning cliente_id into v_id;
  return v_id;
end $$;

-- Escritura de un pedido cerrado (PEDIDO-LISTO). Idempotente por pedido_uid. Devuelve ademas la lista de habituales
-- para que el flujo la guarde en obs_productos_frecuentes (respaldo vivo).
create or replace function api.registrar_pedido(p jsonb) returns jsonb
language plpgsql security definer set search_path = pg_catalog, public, extensions as $$
declare
  v_uid     text := p ->> 'pedido_uid';
  v_texto   text;
  v_cli     bigint;
  v_ped     bigint;
  v_ver     int;
  v_nuevo   boolean := false;
  v_linea   text;
  v_pos     int := 0;
  v_m       text[];
  v_nombre  text;
  v_norm    text;
  v_prod    bigint;
  v_sens    boolean;
  v_pend    int := 0;
  v_permiso boolean;
begin
  -- validaciones de forma (rechazar es mejor que adivinar)
  if v_uid is null or length(v_uid) > 120 or (p ->> 'contacto_lb') is null or length(p ->> 'contacto_lb') > 40
     or (p ->> 'productos_txt') is null or length(p ->> 'productos_txt') > 4000 then
    insert into api.recepciones (endpoint, uid, cuerpo_hash, resultado)
    values ('registrar_pedido', coalesce(left(v_uid, 120), '?') || ':' || gen_random_uuid()::text, digest(p::text, 'sha256'), 'rechazado:forma')
    on conflict do nothing;
    return jsonb_build_object('ok', false, 'motivo', 'solicitud_invalida');
  end if;

  -- tacha telefonos y correos que el cliente haya escrito dentro de la lista
  v_texto := regexp_replace(regexp_replace(p ->> 'productos_txt', '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+', '[dato]', 'g'),
                            '\d[\d\s.-]{6,}\d', '[dato]', 'g');

  v_cli := core.asegurar_cliente(p);

  insert into core.pedidos (pedido_uid, cliente_id, conversacion_uid, solicitado_en, modalidad, sede_id, barrio, pago,
                            fuera_de_horario, texto_original)
  values (v_uid, v_cli, p ->> 'conversacion_uid', coalesce((p ->> 'ts')::timestamptz, now()),
          nullif(p ->> 'modalidad', ''), (select sede_id from core.sedes where sede_id = p ->> 'sede'),
          left(p ->> 'barrio', 60), left(p ->> 'pago', 30), coalesce((p ->> 'fuera_de_horario')::boolean, false), v_texto)
  on conflict (pedido_uid) do nothing
  returning pedido_id into v_ped;

  if v_ped is not null then
    v_nuevo := true; v_ver := 1;
  else
    select pedido_id, version into v_ped, v_ver from core.pedidos where pedido_uid = v_uid;
    if (select texto_original from core.pedidos where pedido_id = v_ped) is not distinct from v_texto then
      insert into api.recepciones (endpoint, uid, cuerpo_hash, resultado)
      values ('registrar_pedido', v_uid, digest(p::text, 'sha256'), 'duplicado') on conflict do nothing;
      return jsonb_build_object('ok', true, 'duplicado', true, 'pedido_id', v_ped,
                                'frecuentes_txt', core.frecuentes_txt(v_cli));
    end if;
    -- solicitud adicional: la lista nueva reemplaza a la anterior y queda historial
    v_ver := v_ver + 1;
    update core.pedidos set texto_original = v_texto, version = v_ver where pedido_id = v_ped;
    delete from core.pedido_lineas where pedido_id = v_ped;
  end if;

  -- lineas: «cantidad [unidad] [de] producto», separadas por «;»
  for v_linea in select btrim(x) from regexp_split_to_table(v_texto, ';') x where btrim(x) <> '' loop
    v_pos := v_pos + 1;
    exit when v_pos > 60;
    v_m := regexp_match(v_linea,
      '^\s*(\d+(?:[.,]\d+)?)\s*(?:(paquetes?|bolsas?|kilos?|kg|libras?|lb|unidades?|und|cajas?|botellas?|litros?|lt|latas?|galones?|docenas?|pacas?|canastas?|bultos?|six\s?pack)\y\s*(?:de\s+)?)?(.*)$', 'i');
    v_nombre := btrim(coalesce(v_m[3], v_linea));
    v_norm   := core.singular(core.normalizar(v_nombre));
    continue when v_norm = '';
    select producto_id into v_prod from core.producto_alias where alias_norm = v_norm;
    v_sens := exists (select 1 from core.terminos_sensibles t where v_norm ~* t.patron)
              or exists (select 1 from core.productos pr join core.categorias c using (categoria_id)
                          where pr.producto_id = v_prod and c.sensible);
    insert into core.pedido_lineas (pedido_id, posicion, texto_original, nombre_texto, nombre_norm, cantidad, unidad,
                                    cantidad_por_confirmar, producto_id, estado_match, sensible)
    values (v_ped, v_pos, left(v_linea, 200), left(v_nombre, 120), left(v_norm, 120),
            nullif(replace(v_m[1], ',', '.'), '')::numeric, lower(v_m[2]),
            v_linea ilike '%cantidad por confirmar%', v_prod,
            case when v_sens then 'sensible' when v_prod is not null then 'exacto' else 'pendiente' end, v_sens);
    if v_prod is null and not v_sens then v_pend := v_pend + 1; end if;
  end loop;

  -- permiso vigente en este momento (puede llegar despues: api.registrar_permiso recalcula)
  select exists (select 1 from core.permisos_datos where cliente_id = v_cli and tipo = 'guardar_pedido'
                  and estado = 'si' and baja_en is null) into v_permiso;
  update core.pedidos set uso_personalizacion = v_permiso where pedido_id = v_ped;

  insert into core.pedido_historial (pedido_id, version, cambio) values (v_ped, v_ver, case when v_nuevo then 'creado' else 'solicitud_adicional' end);
  insert into api.recepciones (endpoint, uid, cuerpo_hash, resultado)
  values ('registrar_pedido', v_uid || '#v' || v_ver, digest(p::text, 'sha256'), 'ok') on conflict do nothing;

  return jsonb_build_object('ok', true, 'duplicado', false, 'pedido_id', v_ped, 'version', v_ver, 'lineas', v_pos,
                            'sin_producto', v_pend, 'frecuentes_txt', core.frecuentes_txt(v_cli));
exception when others then
  return jsonb_build_object('ok', false, 'motivo', 'error_interno');   -- el flujo ve un fallo, deja la marca de pendiente y sigue
end $$;

-- Permisos: RESPUESTA-PREGUNTA, la baja y datos_personales. Idempotente por evento_uid.
create or replace function api.registrar_permiso(p jsonb) returns jsonb
language plpgsql security definer set search_path = pg_catalog, public, extensions as $$
declare
  v_cli  bigint;
  v_tipo text := p ->> 'tipo';
  v_est  text := p ->> 'estado';
  v_baja boolean := coalesce((p ->> 'baja')::boolean, false);
  v_ts   timestamptz := coalesce((p ->> 'ts')::timestamptz, now());
begin
  if v_tipo not in ('guardar_pedido','ofertas') or v_est not in ('si','no','sin_respuesta') or (p ->> 'evento_uid') is null then
    return jsonb_build_object('ok', false, 'motivo', 'solicitud_invalida');
  end if;
  v_cli := core.asegurar_cliente(p);
  if exists (select 1 from core.permisos_historial where evento_uid = p ->> 'evento_uid') then
    return jsonb_build_object('ok', true, 'duplicado', true);
  end if;
  insert into core.permisos_historial (cliente_id, tipo, estado, fecha, origen, texto_version, evento_uid)
  values (v_cli, v_tipo, v_est, v_ts, left(coalesce(p ->> 'origen', '?'), 60), left(p ->> 'texto_version', 60), p ->> 'evento_uid');
  insert into core.permisos_datos (cliente_id, tipo, estado, fecha, origen, texto_version, baja_en)
  values (v_cli, v_tipo, v_est, v_ts, left(coalesce(p ->> 'origen', '?'), 60), left(p ->> 'texto_version', 60),
          case when v_baja or v_est = 'no' then v_ts end)
  on conflict (cliente_id, tipo) do update
     set estado = excluded.estado, fecha = excluded.fecha, origen = excluded.origen,
         texto_version = excluded.texto_version, baja_en = excluded.baja_en;
  if v_tipo = 'guardar_pedido' then
    update core.pedidos set uso_personalizacion = (v_est = 'si' and not v_baja) where cliente_id = v_cli;
  end if;
  if v_baja then
    insert into core.solicitudes_titular (cliente_id, tipo, plazo_hasta, evento_uid)
    values (v_cli, case when v_tipo = 'ofertas' then 'baja_ofertas' else 'supresion' end, now() + interval '15 days', p ->> 'evento_uid')
    on conflict (evento_uid) do nothing;
  end if;
  return jsonb_build_object('ok', true, 'duplicado', false, 'frecuentes_txt', case when v_tipo = 'guardar_pedido' then core.frecuentes_txt(v_cli) end);
exception when others then
  return jsonb_build_object('ok', false, 'motivo', 'error_interno');
end $$;

-- Eventos de atencion (PASO-ASESOR, pendiente de apertura, TOMAR, ETAPA-*, CERRAR y el sondeo de respuestas humanas).
-- Idempotente y tolerante al desorden: cada columna se fija con coalesce/least, no se pisa.
create or replace function api.registrar_evento_atencion(p jsonb) returns jsonb
language plpgsql security definer set search_path = pg_catalog, public, extensions as $$
declare
  v_tipo text := p ->> 'tipo';
  v_ts   timestamptz := (p ->> 'ts')::timestamptz;
  v_conv text := p ->> 'conversacion_uid';
  v_cli  bigint;
  v_ase  int;
begin
  if (p ->> 'evento_uid') is null or v_conv is null or v_ts is null or v_tipo is null then
    return jsonb_build_object('ok', false, 'motivo', 'solicitud_invalida');
  end if;
  if v_ts > now() + interval '10 minutes' or v_ts < now() - interval '7 days' then   -- 7 dias: margen para reponer lo que quedo pendiente en LucidBot
    return jsonb_build_object('ok', false, 'motivo', 'hora_fuera_de_rango');
  end if;
  select cliente_id into v_cli from core.clientes where cuenta_lb = 1207246 and contacto_lb = p ->> 'contacto_lb';
  select asesor_id into v_ase from core.asesores where lb_admin_id = p ->> 'asesor_lb' or usuario_app = p ->> 'asesor_usuario' limit 1;

  insert into core.eventos_atencion (evento_uid, conversacion_uid, cliente_id, tipo, ts, asesor_id, equipo, etapa, detalle)
  values (p ->> 'evento_uid', v_conv, v_cli, v_tipo, v_ts, v_ase, left(p ->> 'equipo', 60), left(p ->> 'etapa', 30), null)
  on conflict (evento_uid) do nothing;
  if not found then return jsonb_build_object('ok', true, 'duplicado', true); end if;

  insert into core.conversaciones (conversacion_uid, cliente_id, iniciada_en, fuera_de_horario)
  values (v_conv, v_cli, v_ts, coalesce((p ->> 'fuera_de_horario')::boolean, false))
  on conflict (conversacion_uid) do nothing;

  update core.conversaciones c set
     cliente_id           = coalesce(c.cliente_id, v_cli),
     iniciada_en          = least(c.iniciada_en, v_ts),
     fuera_de_horario     = c.fuera_de_horario or coalesce((p ->> 'fuera_de_horario')::boolean, false),
     traspaso_en          = case when v_tipo in ('traspaso','pendiente_apertura') then least(coalesce(c.traspaso_en, v_ts), v_ts) else c.traspaso_en end,
     asignada_en          = case when v_tipo in ('asignacion','toma') then least(coalesce(c.asignada_en, v_ts), v_ts) else c.asignada_en end,
     toma_en              = case when v_tipo = 'toma' then least(coalesce(c.toma_en, v_ts), v_ts) else c.toma_en end,
     primera_respuesta_en = case when v_tipo in ('primera_respuesta','respuesta_humana') then least(coalesce(c.primera_respuesta_en, v_ts), v_ts) else c.primera_respuesta_en end,
     cerrada_en           = case when v_tipo = 'cierre' then greatest(coalesce(c.cerrada_en, v_ts), v_ts) else c.cerrada_en end,
     asesor_id            = case when v_tipo in ('toma','asignacion') and v_ase is not null then v_ase else c.asesor_id end,
     etapa                = case when v_tipo = 'etapa' then left(p ->> 'etapa', 30) else c.etapa end,
     estado = case
        when v_tipo = 'cierre'                       then 'cerrada'
        when c.estado = 'cerrada' and v_tipo <> 'reapertura' then c.estado
        when v_tipo in ('toma','asignacion')         then 'con_asesor'
        when v_tipo = 'pendiente_apertura'           then 'pendiente_apertura'
        when v_tipo = 'traspaso' and c.estado in ('bot','pendiente_toma') then 'pendiente_toma'
        when v_tipo in ('inicio','reapertura')       then case when c.estado = 'cerrada' then 'bot' else c.estado end
        else c.estado end,
     actualizada_en = now()
   where c.conversacion_uid = v_conv;

  if v_tipo = 'etapa' and (p ->> 'pedido_uid') is not null then
    update core.pedidos set etapa = (p ->> 'etapa'), etapa_en = v_ts,
           asesor_id = coalesce(v_ase, asesor_id)
     where pedido_uid = p ->> 'pedido_uid' and (p ->> 'etapa') in
           ('solicitado','revisado','alistando','pago_verificado','listo_recoger','con_domiciliario','entregado','dia_siguiente','perdido');
  end if;
  return jsonb_build_object('ok', true, 'duplicado', false);
exception when others then
  return jsonb_build_object('ok', false, 'motivo', 'error_interno');
end $$;

-- -------------------------------------------------------------------------------------
-- 9. Carga desde SIESA (la ejecuta el conector local con rol_carga_siesa). Esbozo de cabecera + lineas.
--    Las huellas ya vienen calculadas desde el servidor de Mi Futuro: aqui no llega ningun documento.
-- -------------------------------------------------------------------------------------
create or replace function etl.cargar_facturas(p_lote jsonb) returns jsonb
language plpgsql security definer set search_path = pg_catalog, public, extensions as $$
declare v_n int := 0; r jsonb; l jsonb;
begin
  -- si una factura se corrigio en SIESA, sus lineas se reemplazan completas
  delete from core.factura_lineas
   where factura_id in (select distinct x ->> 'factura_id' from jsonb_array_elements(p_lote -> 'lineas') x);
  for r in select * from jsonb_array_elements(p_lote -> 'cabeceras') loop
    if (r ->> 'tercero_ref') is not null then
      insert into core.siesa_terceros (tercero_ref) values (decode(r ->> 'tercero_ref', 'hex')) on conflict do nothing;
    end if;
    insert into core.facturas (factura_id, tipo_documento, fecha_hora, sede_id, punto_venta, tercero_ref, subtotal, descuento,
                               impuesto, total, estado, forma_pago, pedido_codigo, siesa_modificado)
    values (r ->> 'factura_id', r ->> 'tipo_documento', (r ->> 'fecha_hora')::timestamptz,
            (select sede_id from core.sedes where sede_id = r ->> 'sede_id'), r ->> 'punto_venta',
            decode(r ->> 'tercero_ref', 'hex'), (r ->> 'subtotal')::numeric, (r ->> 'descuento')::numeric,
            (r ->> 'impuesto')::numeric, (r ->> 'total')::numeric, coalesce(r ->> 'estado', 'emitida'), r ->> 'forma_pago',
            substring(r ->> 'observaciones' from 'MF-PED-\d+'), (r ->> 'siesa_modificado')::timestamptz)
    on conflict (factura_id) do update
       set estado = excluded.estado, total = excluded.total, subtotal = excluded.subtotal, descuento = excluded.descuento,
           impuesto = excluded.impuesto, pedido_codigo = excluded.pedido_codigo, siesa_modificado = excluded.siesa_modificado,
           cargado_en = now()
     where core.facturas.siesa_modificado is distinct from excluded.siesa_modificado;
    v_n := v_n + 1;
  end loop;
  for l in select * from jsonb_array_elements(p_lote -> 'lineas') loop
    insert into core.factura_lineas (factura_id, linea, item_id, producto_id, cantidad, precio_unitario, descuento, impuesto, total_linea)
    select l ->> 'factura_id', (l ->> 'linea')::int, l ->> 'item_id',
           (select producto_id from core.productos where siesa_item_id = l ->> 'item_id'),
           (l ->> 'cantidad')::numeric, (l ->> 'precio_unitario')::numeric, (l ->> 'descuento')::numeric,
           (l ->> 'impuesto')::numeric, (l ->> 'total_linea')::numeric
    where exists (select 1 from core.facturas where factura_id = l ->> 'factura_id')
    on conflict (factura_id, linea) do update
       set cantidad = excluded.cantidad, precio_unitario = excluded.precio_unitario, total_linea = excluded.total_linea;
  end loop;
  return jsonb_build_object('ok', true, 'cabeceras', v_n);
end $$;

-- Cruce factura <-> pedido (nivel A por codigo, B por tercero vinculado + ventana + productos). Reglas por confirmar con datos reales.
create or replace function etl.atribuir_facturas(p_desde date default (current_date - 7)) returns int
language plpgsql security definer set search_path = pg_catalog, public, extensions as $$
declare v_n int; v_b int;
begin
  -- A: la factura trae el codigo del pedido
  insert into core.atribuciones (factura_id, pedido_id, nivel, puntaje, regla_version)
  select f.factura_id, p.pedido_id, 'A_codigo', 1, 'v1'
    from core.facturas f join core.pedidos p on p.codigo = f.pedido_codigo
   where f.estado = 'emitida' and f.fecha_hora >= p_desde
  on conflict do nothing;
  get diagnostics v_n = row_count;

  -- B: mismo tercero vinculado y confirmado, factura dentro de 48 h del pedido, al menos 50 % de los productos reconocidos
  insert into core.atribuciones (factura_id, pedido_id, nivel, puntaje, regla_version)
  select distinct on (c.pedido_id) c.factura_id, c.pedido_id, 'B_probable', c.cobertura, 'v1'
    from (
      select f.factura_id, p.pedido_id,
             (select count(distinct l.producto_id) filter (where fl.producto_id is not null)::numeric
                     / nullif(count(distinct l.producto_id), 0)
                from core.pedido_lineas l
                left join core.factura_lineas fl on fl.factura_id = f.factura_id and fl.producto_id = l.producto_id
               where l.pedido_id = p.pedido_id and l.producto_id is not null) as cobertura,
             f.fecha_hora - p.solicitado_en as dt
        from core.facturas f
        join core.vinculos_cliente_tercero v on v.tercero_ref = f.tercero_ref and v.vigente and v.confirmado_por is not null
        join core.pedidos p on p.cliente_id = v.cliente_id
       where f.estado = 'emitida' and f.fecha_hora >= p_desde
         and f.fecha_hora between p.solicitado_en and p.solicitado_en + interval '48 hours'
         and not exists (select 1 from core.atribuciones a where a.factura_id = f.factura_id or a.pedido_id = p.pedido_id)
    ) c
   where c.cobertura >= 0.5
   order by c.pedido_id, c.cobertura desc, c.dt
  on conflict do nothing;
  get diagnostics v_b = row_count;

  -- compra verificada: solo aqui, desde una factura de SIESA
  update core.pedidos p set verificacion = 'verificado', factura_id = a.factura_id, verificado_en = now()
    from core.atribuciones a where a.pedido_id = p.pedido_id and p.verificacion = 'no_verificado';
  return v_n + v_b;
end $$;

-- Propone vinculos por telefono (huella igual en el chat y en SIESA). Quedan SIN confirmar: el nivel B exige que una persona los confirme.
create or replace function etl.vincular_por_telefono() returns int
language plpgsql security definer set search_path = pg_catalog, public, extensions as $$
declare v_n int;
begin
  insert into core.vinculos_cliente_tercero (cliente_id, tercero_ref, metodo)
  select c.cliente_id, t.tercero_ref, 'telefono'
    from core.clientes c join core.siesa_terceros t on t.telefono_hmac = c.telefono_hmac
   where c.telefono_hmac is not null and c.estado = 'activo'
  on conflict do nothing;
  get diagnostics v_n = row_count;
  return v_n;
end $$;

-- Confirmacion manual de un vinculo: la persona escribe el documento que el cliente dio en la conversacion; la funcion
-- calcula la huella, la compara con la de SIESA y NO guarda el documento. Debe normalizarse igual que en el conector
-- (solo digitos; NIT con o sin digito de verificacion: por acordar con el administrador de SIESA).
create or replace function api.vincular_tercero(p_cliente bigint, p_documento text, p_usuario text) returns jsonb
language plpgsql security definer set search_path = pg_catalog, public, extensions as $$
declare v_ref bytea := core.huella(regexp_replace(coalesce(p_documento, ''), '\D', '', 'g'));
begin
  if v_ref is null or not exists (select 1 from core.siesa_terceros where tercero_ref = v_ref) then
    insert into audit.accesos (usuario, cliente_id, accion) values (p_usuario, p_cliente, 'vincular_tercero:sin_coincidencia');
    return jsonb_build_object('ok', false, 'motivo', 'documento_sin_facturas');
  end if;
  insert into core.vinculos_cliente_tercero (cliente_id, tercero_ref, metodo, confirmado_por, confirmado_en)
  values (p_cliente, v_ref, 'manual', p_usuario, now())
  on conflict (cliente_id, tercero_ref) do update
     set metodo = 'manual', confirmado_por = p_usuario, confirmado_en = now(), vigente = true;
  insert into audit.accesos (usuario, cliente_id, accion) values (p_usuario, p_cliente, 'vincular_tercero');
  return jsonb_build_object('ok', true);
end $$;

-- -------------------------------------------------------------------------------------
-- 10. Retencion y borrado a pedido
-- -------------------------------------------------------------------------------------
create or replace function etl.aplicar_retencion() returns jsonb
language plpgsql security definer set search_path = pg_catalog, public, extensions as $$
declare
  d_sin  int := (select valor::int from core.parametros where clave = 'retencion_pedidos_sin_permiso_dias');
  m_con  int := (select valor::int from core.parametros where clave = 'retencion_pedidos_con_permiso_meses');
  m_ev   int := (select valor::int from core.parametros where clave = 'retencion_eventos_meses');
  a int; b int; c int; d int;
begin
  -- Desidentificar = quitar el vinculo con la persona y el texto libre; quedan los productos y las fechas (sirven para el BI agregado).
  -- pedidos de quien no dio permiso
  with u as (
    update core.pedidos p set cliente_id = null, texto_original = null, uso_personalizacion = false
     where p.cliente_id is not null and p.solicitado_en < now() - make_interval(days => d_sin)
       and not exists (select 1 from core.permisos_datos x where x.cliente_id = p.cliente_id and x.tipo = 'guardar_pedido' and x.estado = 'si' and x.baja_en is null)
    returning p.pedido_id
  ), l as (
    update core.pedido_lineas set texto_original = nombre_texto where pedido_id in (select pedido_id from u)
  )
  select count(*) into a from u;
  -- pedidos de quien dio permiso pero lleva mucho sin actividad
  with u as (
    update core.pedidos p set cliente_id = null, texto_original = null, uso_personalizacion = false
      from core.clientes c
     where p.cliente_id = c.cliente_id and c.ultima_actividad < now() - make_interval(months => m_con)
    returning p.pedido_id
  ), l as (
    update core.pedido_lineas set texto_original = nombre_texto where pedido_id in (select pedido_id from u)
  )
  select count(*) into b from u;
  -- eventos y conversaciones con contacto
  update core.eventos_atencion set cliente_id = null where cliente_id is not null and ts < now() - make_interval(months => m_ev);
  get diagnostics c = row_count;
  update core.conversaciones set cliente_id = null where cliente_id is not null and iniciada_en < now() - make_interval(months => m_ev);
  delete from api.recepciones where recibido_en < now() - interval '30 days';
  perform set_config('botops.retencion', 'on', true);          -- permite al trigger de solo anadir borrar accesos viejos
  delete from audit.accesos where ts < now() - interval '12 months';
  get diagnostics d = row_count;
  perform set_config('botops.retencion', 'off', true);
  return jsonb_build_object('pedidos_sin_permiso', a, 'pedidos_inactivos', b, 'eventos', c, 'accesos', d);
end $$;

-- Borrado a pedido del titular. Lo ejecuta una persona (rol administrador) despues de revisar la solicitud.
-- No borra de SIESA (no es nuestro) ni de LucidBot (lo hace el flujo datos_personales y una persona en el panel).
create or replace function api.ejecutar_borrado(p_solicitud bigint, p_ejecutor text) returns jsonb
language plpgsql security definer set search_path = pg_catalog, public, extensions as $$
declare v_cli bigint;
begin
  select cliente_id into v_cli from core.solicitudes_titular where solicitud_id = p_solicitud and tipo = 'supresion' and estado in ('pendiente','en_proceso');
  if v_cli is null then return jsonb_build_object('ok', false, 'motivo', 'solicitud_no_valida'); end if;
  update core.pedido_lineas set texto_original = nombre_texto
   where pedido_id in (select pedido_id from core.pedidos where cliente_id = v_cli);
  update core.pedidos set cliente_id = null, texto_original = null, uso_personalizacion = false where cliente_id = v_cli;
  update core.eventos_atencion set cliente_id = null where cliente_id = v_cli;
  update core.conversaciones set cliente_id = null where cliente_id = v_cli;
  delete from core.vinculos_cliente_tercero where cliente_id = v_cli;
  delete from core.permisos_datos where cliente_id = v_cli;
  update core.clientes set contacto_lb = 'borrado-' || cliente_id, nombre_pila = null, telefono_hmac = null,
         estado = 'borrado', sede_preferida = null, trato = null where cliente_id = v_cli;
  update core.solicitudes_titular set estado = 'resuelta', resuelta_en = now(), resuelta_por = p_ejecutor where solicitud_id = p_solicitud;
  insert into audit.accesos (usuario, cliente_id, accion) values (p_ejecutor, v_cli, 'borrado');
  return jsonb_build_object('ok', true);
end $$;

-- -------------------------------------------------------------------------------------
-- 11. Vistas del tablero (security_invoker: aplican los permisos y las politicas de quien consulta)
-- -------------------------------------------------------------------------------------
create or replace view tablero.v_atencion_vivo with (security_invoker = true) as
select c.conversacion_uid, c.estado, c.fuera_de_horario, c.traspaso_en, c.asignada_en, c.toma_en, c.primera_respuesta_en, c.asesor_id,
       round(extract(epoch from (now() - c.traspaso_en)) / 60)  as espera_traspaso_min,
       round(extract(epoch from (now() - c.asignada_en)) / 60)  as min_desde_asignacion,
       (c.estado in ('pendiente_toma','pendiente_apertura') and c.asesor_id is null)                  as sin_asignar,
       (c.estado = 'con_asesor' and c.primera_respuesta_en is null
          and now() - c.asignada_en > make_interval(mins => (select valor::int from core.parametros where clave = 'umbral_respuesta_min'))) as asignada_sin_respuesta,
       (c.estado = 'pendiente_apertura')                                                              as espera_fuera_de_horario
  from core.conversaciones c
 where c.estado <> 'cerrada' and c.iniciada_en > now() - interval '7 days';

create or replace view tablero.v_atencion_resumen with (security_invoker = true) as
select count(*) filter (where sin_asignar)                                   as sin_asignar,
       count(*) filter (where asignada_sin_respuesta)                        as asignadas_sin_respuesta,
       count(*) filter (where espera_fuera_de_horario)                       as esperas_fuera_de_horario,
       max(espera_traspaso_min) filter (where sin_asignar)                   as espera_maxima_min,
       now()                                                                 as actualizado
  from tablero.v_atencion_vivo;

-- Por asesor: el administrador ve a todos; cada asesor ve solo lo suyo (politica de filas mas abajo).
create or replace view tablero.v_atencion_por_asesor with (security_invoker = true) as
select a.asesor_id, a.nombre,
       count(*) filter (where c.toma_en >= date_trunc('day', now()))                                        as tomadas_hoy,
       count(*) filter (where c.estado = 'con_asesor')                                                      as abiertas,
       count(*) filter (where c.estado = 'con_asesor' and c.primera_respuesta_en is null)                   as sin_respuesta,
       percentile_cont(0.5) within group (order by extract(epoch from (c.toma_en - c.traspaso_en)) / 60)
         filter (where c.toma_en >= now() - interval '7 days' and c.traspaso_en is not null)                as mediana_min_hasta_toma,
       percentile_cont(0.5) within group (order by extract(epoch from (c.primera_respuesta_en - c.traspaso_en)) / 60)
         filter (where c.primera_respuesta_en >= now() - interval '7 days' and c.traspaso_en is not null)   as mediana_min_primera_respuesta
  from core.asesores a left join core.conversaciones c on c.asesor_id = a.asesor_id
 group by a.asesor_id, a.nombre;

create or replace view tablero.v_ficha_cliente with (security_invoker = true) as
select c.cliente_id, c.contacto_lb, c.nombre_pila, c.canal, c.tipo_cliente, c.sede_preferida, c.estado, c.creado_en, c.ultima_actividad,
       (select estado from core.permisos_datos x where x.cliente_id = c.cliente_id and x.tipo = 'guardar_pedido') as permiso_guardar,
       (select estado from core.permisos_datos x where x.cliente_id = c.cliente_id and x.tipo = 'ofertas')        as permiso_ofertas,
       (select baja_en from core.permisos_datos x where x.cliente_id = c.cliente_id and x.tipo = 'ofertas')       as baja_ofertas_en,
       core.frecuentes_txt(c.cliente_id) as suele_llevar,
       (select count(*) from core.pedidos p where p.cliente_id = c.cliente_id) as pedidos
  from core.clientes c where c.estado <> 'borrado';

-- Cola de normalizacion: textos de producto que nadie ha asociado todavia, con la sugerencia mas parecida.
create or replace view tablero.v_cola_productos with (security_invoker = true) as
select l.nombre_norm, count(*) as veces, count(distinct l.pedido_id) as pedidos,
       (select pr.producto_id from core.productos pr order by similarity(core.singular(core.normalizar(pr.nombre_canonico)), l.nombre_norm) desc limit 1) as sugerido_id,
       (select similarity(core.singular(core.normalizar(pr.nombre_canonico)), l.nombre_norm) from core.productos pr
         order by similarity(core.singular(core.normalizar(pr.nombre_canonico)), l.nombre_norm) desc limit 1) as similitud
  from core.pedido_lineas l where l.estado_match = 'pendiente'
 group by l.nombre_norm order by count(*) desc;

-- -------------------------------------------------------------------------------------
-- 12. Vistas analiticas (BI). Sin nombre, telefono ni contacto: solo referencias seudonimas.
-- -------------------------------------------------------------------------------------
create or replace view bi.dim_fecha as
select d::date as fecha, extract(isodow from d)::int as dia_semana, extract(month from d)::int as mes,
       extract(year from d)::int as anio, to_char(d, 'YYYY-MM') as anio_mes
  from generate_series(date '2024-01-01', date '2030-12-31', interval '1 day') d;

create or replace view bi.dim_cliente as
select coalesce(encode(v.tercero_ref, 'hex'), 'c' || c.cliente_id::text) as cliente_key,
       c.tipo_cliente, c.sede_preferida, (v.tercero_ref is not null) as tiene_factura_vinculada,
       (select estado = 'si' from core.permisos_datos x where x.cliente_id = c.cliente_id and x.tipo = 'ofertas') as acepta_ofertas
  from core.clientes c
  left join core.vinculos_cliente_tercero v on v.cliente_id = c.cliente_id and v.vigente and v.confirmado_por is not null
 where c.estado = 'activo';

create or replace view bi.fact_factura as
select f.factura_id, f.fecha_hora, (f.fecha_hora at time zone 'America/Bogota')::date as fecha, f.sede_id, f.punto_venta,
       coalesce(encode(f.tercero_ref, 'hex'), 'sin_identificar') as cliente_key,
       f.total, f.subtotal, f.descuento, f.estado,
       case when a.nivel = 'A_codigo' then 'bot_seguro' when a.nivel = 'B_probable' then 'bot_probable' else 'caja' end as canal
  from core.facturas f left join core.atribuciones a on a.factura_id = f.factura_id
 where f.estado = 'emitida';

create or replace view bi.fact_venta_linea as
select fl.factura_id, fl.linea, f.fecha, f.sede_id, f.cliente_key, f.canal, fl.producto_id, fl.item_id,
       fl.cantidad, fl.total_linea, pr.nombre_canonico, c.nombre as categoria
  from core.factura_lineas fl
  join bi.fact_factura f on f.factura_id = fl.factura_id
  left join core.productos pr on pr.producto_id = fl.producto_id
  left join core.categorias c on c.categoria_id = pr.categoria_id;

-- Ticket medio por mes, sede y canal (media y mediana; sin anuladas).
create or replace view bi.v_ticket_medio as
select to_char(fecha, 'YYYY-MM') as anio_mes, sede_id, canal,
       count(*) as facturas, round(avg(total), 0) as ticket_medio,
       round((percentile_cont(0.5) within group (order by total))::numeric, 0) as ticket_mediano
  from bi.fact_factura group by 1, 2, 3;

-- Recompra: de los clientes identificados, porcentaje con una segunda compra dentro de la ventana (por defecto 90 dias).
create or replace view bi.v_recompra as
with compras as (
  select cliente_key, fecha, row_number() over (partition by cliente_key order by fecha) as n,
         lead(fecha) over (partition by cliente_key order by fecha) as siguiente
    from (select distinct cliente_key, fecha from bi.fact_factura where cliente_key <> 'sin_identificar') x
), primera as (
  select cliente_key, fecha as primera, siguiente - fecha as dias_a_segunda from compras where n = 1
)
select to_char(primera, 'YYYY-MM') as cohorte, count(*) as clientes_nuevos,
       count(*) filter (where dias_a_segunda <= (select valor::int from core.parametros where clave = 'recurrente_ventana_dias')) as con_recompra,
       round(100.0 * count(*) filter (where dias_a_segunda <= (select valor::int from core.parametros where clave = 'recurrente_ventana_dias')) / count(*), 1) as pct_recompra,
       percentile_cont(0.5) within group (order by dias_a_segunda) as mediana_dias_a_segunda
  from primera group by 1;

-- Clientes en riesgo: llevan mas dias sin comprar que el doble de su ritmo habitual (y mas que el minimo de inactividad).
create or replace view bi.v_clientes_riesgo as
with d as (
  select cliente_key, fecha, fecha - lag(fecha) over (partition by cliente_key order by fecha) as gap
    from (select distinct cliente_key, fecha from bi.fact_factura where cliente_key <> 'sin_identificar') x
), r as (
  select cliente_key, count(*) as compras, max(fecha) as ultima,
         percentile_cont(0.5) within group (order by gap) as mediana_gap
    from d group by cliente_key
)
select r.cliente_key, r.compras, r.ultima, (current_date - r.ultima) as dias_sin_comprar, r.mediana_gap,
       dc.tipo_cliente, dc.tiene_factura_vinculada, coalesce(dc.acepta_ofertas, false) as acepta_ofertas
  from r left join bi.dim_cliente dc using (cliente_key)
 where r.compras >= 3
   and (current_date - r.ultima) > greatest(2 * coalesce(r.mediana_gap, 30),
                                            (select valor::int from core.parametros where clave = 'inactivo_dias'));

-- Productos que van juntos (canasta). Vista materializada: se refresca de noche. Solo los 500 productos mas vendidos y pares con >= 30 facturas.
create materialized view bi.mv_pares_productos as
with base as (
  select distinct l.factura_id, l.producto_id from bi.fact_venta_linea l
   where l.fecha >= current_date - 365 and l.producto_id is not null
), top as (
  select producto_id from base group by 1 order by count(*) desc limit 500
), b as (select * from base where producto_id in (select producto_id from top)),
tot as (select count(distinct factura_id) as n from b),
pr as (select producto_id, count(*) as n from b group by 1)
select a.producto_id as producto_a, c.producto_id as producto_b, count(*) as facturas_juntos,
       round(count(*)::numeric / (select n from tot), 5) as soporte,
       round(count(*)::numeric / pa.n, 3) as confianza_a_b,
       round((count(*)::numeric / (select n from tot)) / ((pa.n::numeric / (select n from tot)) * (pc.n::numeric / (select n from tot))), 2) as lift
  from b a join b c on a.factura_id = c.factura_id and a.producto_id < c.producto_id
  join pr pa on pa.producto_id = a.producto_id join pr pc on pc.producto_id = c.producto_id
 group by a.producto_id, c.producto_id, pa.n, pc.n
having count(*) >= 30;
create unique index on bi.mv_pares_productos (producto_a, producto_b);

-- Ventas atribuibles al bot frente a caja. Se informan dos cifras: seguras (solo nivel A) y hasta probables (A + B).
create or replace view bi.v_ventas_bot_vs_caja as
select to_char(fecha, 'YYYY-MM') as anio_mes,
       sum(total)                                                    as ventas_totales,
       sum(total) filter (where canal = 'bot_seguro')                as bot_seguro,
       sum(total) filter (where canal in ('bot_seguro','bot_probable')) as bot_hasta_probable,
       round(100.0 * sum(total) filter (where canal = 'bot_seguro') / nullif(sum(total), 0), 2)                        as pct_bot_seguro,
       round(100.0 * sum(total) filter (where canal in ('bot_seguro','bot_probable')) / nullif(sum(total), 0), 2)      as pct_bot_hasta_probable
  from bi.fact_factura group by 1;

create or replace view bi.v_conversion_pedidos as
select to_char(p.solicitado_en at time zone 'America/Bogota', 'YYYY-MM') as anio_mes,
       count(*) as pedidos_solicitados,
       count(*) filter (where p.verificacion = 'verificado') as pedidos_con_factura,
       round(100.0 * count(*) filter (where p.verificacion = 'verificado') / count(*), 1) as pct_con_factura,
       percentile_cont(0.5) within group (order by extract(epoch from (p.verificado_en - p.solicitado_en)) / 3600)
         filter (where p.verificacion = 'verificado') as mediana_horas_a_factura
  from core.pedidos p group by 1;

-- Audiencias: lista de referencias, NUNCA un envio. Solo cuenta quien dio permiso de ofertas y no pidio la baja.
create or replace view bi.v_audiencia_riesgo as
select cliente_key, dias_sin_comprar, compras from bi.v_clientes_riesgo
 where acepta_ofertas and tiene_factura_vinculada;

-- -------------------------------------------------------------------------------------
-- 13. Roles de base de datos (minimo privilegio). Las contrasenas las pone una persona, fuera de este archivo.
-- -------------------------------------------------------------------------------------
do $$
declare r text;
begin
  foreach r in array array['rol_bot_escritura','rol_bot_lectura','rol_carga_siesa','rol_etl','rol_t_vendedora',
                           'rol_t_asesor','rol_t_admin','rol_bi_lectura','rol_respaldo'] loop
    if not exists (select 1 from pg_roles where rolname = r) then
      execute format('create role %I nologin', r);   -- se habilita con: alter role <r> login password '<MIFUTURO_PG_...>'
    end if;
  end loop;
end $$;

revoke all on schema public from public;
revoke all on all tables    in schema core, api, etl, tablero, bi, audit from public;
revoke all on all functions in schema core, api, etl, audit from public;
alter default privileges in schema core, api, etl, audit revoke execute on functions from public;

-- Bot: solo ejecuta funciones; no ve tablas.
grant usage on schema api to rol_bot_escritura, rol_bot_lectura;
grant execute on function api.registrar_pedido(jsonb), api.registrar_permiso(jsonb), api.registrar_evento_atencion(jsonb) to rol_bot_escritura;
grant execute on function api.contexto_cliente(text, text) to rol_bot_lectura;
alter role rol_bot_lectura   set statement_timeout = '700ms';
alter role rol_bot_escritura set statement_timeout = '3s';
alter role rol_bot_lectura   connection limit 10;
alter role rol_bot_escritura connection limit 10;
alter role rol_bot_lectura   set default_transaction_read_only = on;

-- Carga de SIESA: solo sus funciones.
grant usage on schema etl to rol_carga_siesa, rol_etl;
grant execute on function etl.cargar_facturas(jsonb) to rol_carga_siesa;
grant execute on function etl.atribuir_facturas(date), etl.aplicar_retencion() to rol_etl;
grant insert, update on etl.cargas to rol_carga_siesa, rol_etl;
grant usage on sequence etl.cargas_carga_id_seq to rol_carga_siesa, rol_etl;

-- Tablero: por vistas y por tablas que el equipo edita, con politicas de filas.
grant usage on schema core, tablero, audit to rol_t_vendedora, rol_t_asesor, rol_t_admin;
grant select on tablero.v_atencion_vivo, tablero.v_atencion_resumen, tablero.v_ficha_cliente to rol_t_vendedora, rol_t_asesor, rol_t_admin;
grant select on tablero.v_atencion_por_asesor, tablero.v_cola_productos to rol_t_asesor, rol_t_admin;
grant select on core.clientes, core.permisos_datos, core.pedidos, core.pedido_lineas, core.conversaciones, core.eventos_atencion,
                core.productos, core.categorias, core.sedes, core.asesores, core.promociones, core.promocion_productos,
                core.promocion_categorias, core.promocion_sedes, core.facturas, core.factura_lineas, core.parametros,
                core.vinculos_cliente_tercero, core.atribuciones
  to rol_t_vendedora, rol_t_asesor, rol_t_admin;     -- la matriz fina (que ve cada rol) va en vistas y politicas: diseno 6.4
grant usage on schema api to rol_t_asesor, rol_t_admin;
grant insert, update on core.promociones, core.promocion_productos, core.promocion_categorias, core.promocion_sedes to rol_t_vendedora, rol_t_admin;
grant usage on sequence core.promociones_promo_id_seq to rol_t_vendedora, rol_t_admin;
grant insert, update, delete on core.promocion_productos, core.promocion_categorias, core.promocion_sedes to rol_t_vendedora, rol_t_admin;
grant insert, update on core.producto_alias to rol_t_asesor, rol_t_admin;                 -- confirmar a que producto equivale un texto
grant update (producto_id, estado_match) on core.pedido_lineas to rol_t_asesor, rol_t_admin;
grant execute on function api.vincular_tercero(bigint, text, text) to rol_t_asesor, rol_t_admin;   -- no hay insert directo en vinculos
grant insert on audit.accesos to rol_t_vendedora, rol_t_asesor, rol_t_admin;
grant select on audit.cambios, audit.accesos, core.solicitudes_titular, core.permisos_historial to rol_t_admin;
grant update, insert on core.parametros, core.terminos_sensibles, core.asesores, core.productos, core.categorias to rol_t_admin;
grant delete on core.promociones to rol_t_admin;
grant execute on function api.ejecutar_borrado(bigint, text) to rol_t_admin;
grant execute on function core.frecuentes_txt(bigint) to rol_t_vendedora, rol_t_asesor, rol_t_admin;   -- la usa tablero.v_ficha_cliente

-- BI: solo el esquema bi.
grant usage on schema bi to rol_bi_lectura;
grant select on all tables in schema bi to rol_bi_lectura;
alter default privileges in schema bi grant select on tables to rol_bi_lectura;

-- Politicas de filas (RLS). La aplicacion fija, al abrir la sesion: set local app.usuario = '<correo>'; set local app.asesor_id = '<id>'.
alter table core.promociones enable row level security;
create policy promos_ver      on core.promociones for select using (true);
create policy promos_editar   on core.promociones for update to rol_t_vendedora, rol_t_admin using (estado <> 'archivada' or pg_has_role('rol_t_admin','member')) with check (true);
create policy promos_crear    on core.promociones for insert to rol_t_vendedora, rol_t_admin with check (true);
create policy promos_borrar   on core.promociones for delete to rol_t_admin using (estado = 'borrador');

alter table core.asesores enable row level security;      -- el nombre del asesor es dato laboral
create policy asesores_admin  on core.asesores for all to rol_t_admin using (true) with check (true);
create policy asesores_propio on core.asesores for select to rol_t_asesor, rol_t_vendedora using (asesor_id = nullif(current_setting('app.asesor_id', true), '')::int);

-- Nota: las politicas del resto de tablas (clientes, pedidos, ...) son de lectura para los tres roles del tablero y se
-- declaran igual cuando se confirme la matriz de permisos (diseno 6.4). rol_bot_* y rol_carga_siesa no tienen ningun acceso directo.

-- -------------------------------------------------------------------------------------
-- 14. Tareas programadas (pg_cron o n8n; Bogota = UTC-5). Cada una es un recurso que Henry debe autorizar (diseno 7.2).
-- -------------------------------------------------------------------------------------
-- select cron.schedule('retencion',      '30 9 * * *',  $$select etl.aplicar_retencion()$$);       -- 04:30 Bogota
-- select cron.schedule('atribucion',     '15 8 * * *',  $$select etl.atribuir_facturas(current_date - 7)$$);   -- 03:15 Bogota
-- select cron.schedule('pares_refresco', '45 8 * * *',  $$refresh materialized view concurrently bi.mv_pares_productos$$);
