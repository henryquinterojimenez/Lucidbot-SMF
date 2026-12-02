-- =====================================================================================
-- Mi Futuro · Fase 2 · AMPLIACION del esquema (2026-12-01, tarde)
-- Personal por roles, domiciliarios propios y externos, clientes corporativos con
-- credito y lista de precios, y preferencias de atencion pedidas por el cliente.
-- Estado: PROPUESTO. Borrador SIN EJECUTAR y SIN VALIDAR contra un servidor.
-- Se aplica DESPUES de esquema.sql (usa core.sedes, core.clientes, core.asesores,
-- core.pedidos, core.productos y el trigger de auditoria de ese archivo).
-- Decisiones de Henry (2026-12-01): domiciliarios propios y externos; algunos
-- corporativos tienen credito y los precios pueden variar (hay lista de precios);
-- «sin menu» lo pide el cliente; se guarda el telefono de los empleados.
-- Ley 1581: empleados y contratistas externos ya firman la autorizacion al vincularse
-- (Henry, 2026-12-02); personal.autorizacion_datos_en guarda la fecha. Las empresas
-- cliente ya tienen firmada la autorizacion de sus contactos corporativos.
-- =====================================================================================

-- -------------------------------------------------------------------------------------
-- A. Personal (todas las personas del equipo, con uno o varios roles)
-- -------------------------------------------------------------------------------------

-- Empresas que prestan domicilios a Mi Futuro (no confundir con clientes corporativos).
create table core.proveedores_domicilio (
  proveedor_id   serial primary key,
  nombre         text not null unique,
  nit            text,                            -- dato de empresa, no personal
  telefono       text,                            -- linea de la empresa
  tarifa_base    numeric(12,2),                   -- [P] si se paga por servicio
  activo         boolean not null default true
);

create table core.personal (
  personal_id    serial primary key,
  nombre         text not null,
  telefono       text,                            -- decision de Henry: se guarda; solo lo ve el administrador (RLS)
  vinculo        text not null default 'propio' check (vinculo in ('propio','externo')),
  proveedor_id   int references core.proveedores_domicilio,   -- obligatorio si vinculo = 'externo'
  lb_admin_id    text unique,                     -- usuario del panel de LucidBot, si lo tiene (atribucion, MON-07)
  usuario_app    text unique,                     -- identidad en el tablero
  activo         boolean not null default true,
  autorizacion_datos_en timestamptz,              -- fecha de la autorizacion firmada al vincularse (empleado o contratista)
  creado_en      timestamptz not null default now(),
  check (vinculo = 'propio' or proveedor_id is not null)
);

-- Un rol por fila, con sede y vigencia. Una persona puede ser asesora y alistadora a la vez.
create table core.personal_roles (
  personal_id    int  not null references core.personal on delete cascade,
  rol            text not null check (rol in ('asesor','vendedora','alistador','domiciliario','cajero','supervisor','administrador')),
  sede_id        text references core.sedes,      -- null = todas las sedes
  turno          text,                            -- texto libre o codigo de turno [P]
  desde          date not null default current_date,
  hasta          date,                            -- null = vigente
  primary key (personal_id, rol, desde),
  check (hasta is null or hasta >= desde)
);
create index personal_roles_vigentes on core.personal_roles (rol, sede_id) where hasta is null;

-- Compatibilidad: core.asesores (esquema.sql) queda enlazado con personal.
-- Migracion propuesta: cada asesor existente se crea en core.personal y se anota aqui.
alter table core.asesores add column personal_id int unique references core.personal;

-- Quien hizo que en cada pedido (alisto, entrego, cobro, reviso).
create table core.pedido_asignaciones (
  pedido_id      bigint not null references core.pedidos on delete cascade,
  rol            text   not null check (rol in ('asesor','alistador','domiciliario','cajero','supervisor')),
  personal_id    int    not null references core.personal,
  asignado_en    timestamptz not null default now(),
  liberado_en    timestamptz,                     -- reasignacion: se cierra la fila anterior y se abre otra
  motivo         text,                            -- 'reasignado_sin_respuesta' (MON-07), 'cambio_turno', ...
  primary key (pedido_id, rol, asignado_en)
);
create index pedido_asig_persona on core.pedido_asignaciones (personal_id, asignado_en desc);

-- -------------------------------------------------------------------------------------
-- B. Clientes corporativos
-- -------------------------------------------------------------------------------------

-- Listas de precios. Los precios viven en SIESA; aqui va la referencia y, si hace falta, el detalle.
create table core.listas_precios (
  lista_id        serial primary key,
  nombre          text not null unique,
  siesa_lista_ref text,                           -- codigo de la lista en SIESA [P: si existe y como se llama]
  vigente_desde   date,
  vigente_hasta   date,
  activa          boolean not null default true
);
create table core.lista_precio_items (           -- opcional: solo si la lista no esta en SIESA
  lista_id     int    not null references core.listas_precios on delete cascade,
  producto_id  bigint not null references core.productos,
  precio       numeric(12,2) not null check (precio >= 0),
  unidad       text,
  primary key (lista_id, producto_id)
);

create table core.empresas (
  empresa_id      serial primary key,
  nit             text unique,                    -- dato de empresa
  razon_social    text not null,
  nombre_corto    text,
  sede_id         text references core.sedes,     -- sede que la atiende
  asesor_id       int references core.personal,   -- asesor de cuenta: el bot la pasa directo a esa persona
  lista_id        int references core.listas_precios,  -- null = precio general
  credito         boolean not null default false,
  cupo_credito    numeric(14,2),                  -- null = sin cupo definido
  plazo_dias      int check (plazo_dias is null or plazo_dias between 0 and 180),
  dias_pedido     text[],                         -- p. ej. {lunes,jueves}; para recordatorios internos, no para envios
  siesa_tercero_ref bytea,                        -- huella HMAC del tercero en SIESA (mismo metodo que vinculos_cliente_tercero)
  notas           text,
  activa          boolean not null default true,
  creado_en       timestamptz not null default now(),
  check (credito or (cupo_credito is null and plazo_dias is null))
);

-- Quien escribe por WhatsApp en nombre de la empresa y que puede hacer.
create table core.empresa_contactos (
  empresa_id   int    not null references core.empresas on delete cascade,
  cliente_id   bigint not null references core.clientes on delete cascade,
  papel        text   not null check (papel in ('compra','autoriza','paga','recibe')),
  desde        date   not null default current_date,
  hasta        date,
  primary key (empresa_id, cliente_id, papel)
);
create index empresa_contactos_cliente on core.empresa_contactos (cliente_id) where hasta is null;

-- tipo_cliente de core.clientes admite 'corporativo'.
alter table core.clientes drop constraint if exists clientes_tipo_cliente_check;
alter table core.clientes add constraint clientes_tipo_cliente_check
  check (tipo_cliente in ('hogar','negocio','mayorista','corporativo','sin_clasificar'));

-- -------------------------------------------------------------------------------------
-- C. Preferencias de atencion pedidas por el cliente (con historia)
--    «No quiero publicidad» NO va aqui: es permisos_datos tipo 'ofertas' = 'no' (esquema.sql),
--    para no tener dos fuentes de verdad. «No contactar» es clientes.estado = 'baja'.
-- -------------------------------------------------------------------------------------
create table core.preferencias_atencion (
  cliente_id      bigint primary key references core.clientes on delete cascade,
  sin_menu        boolean not null default false, -- el cliente pidio no pasar por el menu: directo a una persona
  horario_preferido text,                         -- 'manana', 'tarde', o texto [P]
  asesor_preferido int references core.personal,
  actualizado_en  timestamptz not null default now()
);
create table core.preferencias_historial (       -- solo se anade
  evento_uid   text primary key,                  -- idempotencia
  cliente_id   bigint not null references core.clientes on delete cascade,
  campo        text not null check (campo in ('sin_menu','horario_preferido','asesor_preferido')),
  valor        text,
  origen       text not null check (origen in ('cliente_chat','asesor_por_pedido_del_cliente','tablero')),
  registrado_por int references core.personal,    -- si lo anoto una persona
  texto_cliente text,                             -- frase del cliente, tachada de telefonos y correos
  ts           timestamptz not null default now()
);

-- -------------------------------------------------------------------------------------
-- D. Seguridad: auditoria y filas
-- -------------------------------------------------------------------------------------
-- audit.registrar_cambio(<columna clave>) es la de esquema.sql (linea 461).
create trigger aud_personal          after insert or update or delete on core.personal          for each row execute function audit.registrar_cambio('personal_id');
create trigger aud_personal_roles    after insert or update or delete on core.personal_roles    for each row execute function audit.registrar_cambio('personal_id');
create trigger aud_empresas          after insert or update or delete on core.empresas          for each row execute function audit.registrar_cambio('empresa_id');
create trigger aud_empresa_contactos after insert or update or delete on core.empresa_contactos for each row execute function audit.registrar_cambio('empresa_id');
create trigger aud_listas_precios    after insert or update or delete on core.listas_precios    for each row execute function audit.registrar_cambio('lista_id');

alter table core.personal enable row level security;
create policy personal_admin  on core.personal for all to rol_t_admin using (true) with check (true);
create policy personal_propio on core.personal for select to rol_t_asesor, rol_t_vendedora
  using (personal_id = nullif(current_setting('app.personal_id', true), '')::int);

alter table core.empresas enable row level security;
create policy empresas_admin  on core.empresas for all to rol_t_admin using (true) with check (true);
create policy empresas_asesor on core.empresas for select to rol_t_asesor, rol_t_vendedora using (true);
-- El cupo de credito solo lo ve el administrador: vista sin esas columnas para los demas.
create view tablero.empresas_operacion with (security_invoker = true) as
  select empresa_id, razon_social, nombre_corto, sede_id, asesor_id, lista_id, credito, dias_pedido, activa
  from core.empresas;

grant select, insert, update on core.personal, core.personal_roles, core.proveedores_domicilio,
  core.empresas, core.empresa_contactos, core.listas_precios, core.lista_precio_items to rol_t_admin;
grant select on tablero.empresas_operacion to rol_t_asesor, rol_t_vendedora;
grant select, insert on core.pedido_asignaciones to rol_t_asesor, rol_t_admin;
grant select on core.preferencias_atencion to rol_t_asesor, rol_t_vendedora, rol_t_admin;

-- -------------------------------------------------------------------------------------
-- E. Lo que el bot recibe (se anade a la respuesta de api.contexto_cliente)
--    es_corporativo, empresa (nombre_corto), credito (si/no, nunca el cupo),
--    sin_menu, asesor_cuenta_lb (lb_admin_id del asesor de la empresa o preferido).
--    No se envia: telefono de empleados, NIT, cupo, plazo.
-- -------------------------------------------------------------------------------------
create or replace view api.v_contexto_atencion as
  select c.cliente_id, c.contacto_lb,
         (ec.empresa_id is not null)              as es_corporativo,
         e.nombre_corto                           as empresa,
         coalesce(e.credito, false)               as credito,
         coalesce(pa.sin_menu, false)             as sin_menu,
         coalesce(pe.lb_admin_id, pp.lb_admin_id) as asesor_cuenta_lb
  from core.clientes c
  left join core.empresa_contactos ec on ec.cliente_id = c.cliente_id and ec.hasta is null
  left join core.empresas e           on e.empresa_id = ec.empresa_id and e.activa
  left join core.personal pe          on pe.personal_id = e.asesor_id and pe.activo
  left join core.preferencias_atencion pa on pa.cliente_id = c.cliente_id
  left join core.personal pp          on pp.personal_id = pa.asesor_preferido and pp.activo;
-- Solo la usa api.contexto_cliente (security definer); ningun rol la lee directo.
revoke all on api.v_contexto_atencion from public;
