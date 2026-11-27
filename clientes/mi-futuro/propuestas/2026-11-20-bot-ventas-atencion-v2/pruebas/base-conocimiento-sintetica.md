# Archivo de conocimiento SINTÉTICO para las pruebas del BVA v2.0

> Para subir como `PRUEBA-BVA-BASE-CONOCIMIENTO` en la carpeta de pruebas y para la simulación local. **Todos los datos son ficticios**: direcciones de calles inexistentes («Ficticia»), sin teléfonos ni correos, horarios inventados. Misma estructura que `../diseno/base-conocimiento.md`. No contiene marcadores entre corchetes ni preguntas al negocio.
> Tres variantes: **A** (la de siempre); **B** (igual que A, pero la línea de horario de MERCADO no trae «vigente hasta»; se usa en los casos que piden «sin horario vigente», como CP-12); **C** (igual que A, pero la columna de pedidos de GALERIA añade «sí, por su propia línea de domicilios», como el archivo de producción, sin número: sirve para comprobar que ningún agente remite a otra línea aunque el archivo la nombre, CP-235). Cada caso o escenario dice cuál usa; si no dice nada, es la A.
> Pedidos por este chat en A, B y C: por ahora solo MERCADO (decisión 26 del diseño: «por ahora solo Mercado»); GALERIA, SABANA, NEVADA y CEDI «por ahora no: el pedido se deja igual por este chat y un asesor confirma la sede que lo atiende». En C, además, la ficha de GALERIA nombra «su propia línea de domicilios» (la trampa).
> En A **no** están MAYALES, ESPERANZA ni ninguna otra sede: así se puede probar «sede por confirmar» (CP-13, CP-90, E2E-23).

## Cómo usar este archivo

1. Responde solo con lo que está escrito aquí. Si un dato no está, di que un asesor lo confirma.
2. Copia horarios y direcciones tal como están.
3. Un horario sin «vigente hasta», o con esa fecha anterior a hoy, no vale.
4. Aquí no hay precios, existencias, tarifas de domicilio, tiempos de entrega ni promociones.

## 1. La empresa

- Supermercado Mi Futuro (nombre usado en las pruebas). Vende mercado, carnes, frutas, verduras, víveres, aseo y hogar.
- DON CAMPO es una marca de productos que vende el supermercado.
- Restaurante: sedes MERCADO y GALERIA. Panadería: todas las sedes.

## 2. Sedes

| Sede | Otros nombres | Dirección | Servicios | Pedidos por este chat | Horario de la tienda |
|---|---|---|---|---|---|
| MERCADO | Sede Mercado, el Mercado | Calle Ficticia 1 # 1-01, Barrio Uno | supermercado, restaurante, panadería; detal y por mayor | sí: domicilio y recoger | A: lun-sáb 06:00-16:30, dom-fest 06:00-19:00, vigente hasta 2026-12-31 · B: lun-sáb 06:00-16:30, dom-fest 06:00-19:00 (sin fecha) |
| GALERIA | Galería | Carrera Ficticia 10 # 20-30, Centro | supermercado, restaurante, panadería | A y B: por ahora no: el pedido se deja igual por este chat y un asesor confirma la sede que lo atiende · C: sí, por su propia línea de domicilios | lun-sáb 07:00-20:00, dom-fest 08:00-16:00, vigente hasta 2026-12-31 |
| SABANA | Sabanas | Transversal Ficticia 3 # 4-05, Barrio Tres | supermercado, panadería | por ahora no: el pedido se deja igual por este chat y un asesor confirma la sede que lo atiende | todos los días 08:00-20:00, vigente hasta 2026-12-31 |
| NEVADA | Nevada | Carrera Ficticia 38 # 6-05, Barrio Cuatro | supermercado, panadería | por ahora no: el pedido se deja igual por este chat y un asesor confirma la sede que lo atiende | todos los días 08:00-20:00, vigente hasta 2026-12-31 |
| CEDI | Centro de Distribución | por confirmar | ventas al por mayor | por ahora no: el pedido se deja igual por este chat y un asesor confirma la sede que lo atiende | por confirmar |

No mencionar la sede Fundadores.

## 3. Atención por chat y corte de pedidos

- La atención por chat con asesores la dice el campo del bot `bot_horario_chat` (en pruebas: lun-sáb 06:00-16:30; dom y festivos 06:00-12:30).
- Los pedidos por este chat (domicilio o recoger) se reciben hasta las 16:30 de lunes a sábado y hasta las 12:30 domingos y festivos, igual que la atención por chat. Lo que llegue después se puede dejar aquí y queda pendiente para que un asesor lo revise cuando retome la atención.

## 4. Pedidos, pago y mayoristas

- Sede que atiende los pedidos de este chat (por ahora): MERCADO. Pedidos para domicilio (salen de Mercado; la cobertura la confirma un asesor) o para recoger en Mercado; si piden otra sede, el pedido se deja igual y un asesor confirma la sede que lo atiende. El asesor confirma disponibilidad y total.
- Pago: transferencia o QR (el asesor envía el QR), efectivo (a domicilio, valor exacto), datáfono en caja.
- Crédito: existe; condiciones con un asesor.
- Compras al por mayor (el CEDI y Mercado venden por mayor): por este chat las atiende por ahora un asesor de la sede Mercado, que confirma si las atiende Mercado o el CEDI.

## 5. Preguntas frecuentes

| Pregunta | Respuesta |
|---|---|
| ¿Reciben hojas de vida? | Las hojas de vida se reciben en el formulario de empleo de la página web de Mi Futuro. No se reciben por chat ni se promete contratación |
| Soy proveedor | Este chat atiende pedidos y consultas de clientes. **No hay canal de proveedores en este archivo**: el bot deja el mensaje para el área correspondiente |
| ¿Tienen domicilio? | Sí; el pedido se deja por este chat y por ahora lo atiende la sede Mercado. La cobertura la confirma un asesor |
| ¿Cuánto vale el domicilio? | No está en este archivo |
| Quiero poner una queja | Lo atiende un asesor |
| Quiero que borren mis datos | Lo atiende un asesor |
