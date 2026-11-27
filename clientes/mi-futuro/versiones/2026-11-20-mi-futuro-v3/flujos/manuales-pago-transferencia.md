# Flujo «Transferencia» (Mi Futuro v3 / MANUALES / METODO DE PAGO)

- **Id**: 1778202942594 · **Estado**: activo · **Bandeja de entrada**: no · **Modificado**: 2026-05-07 · **Nodos**: 3
- **Lo inicia**: ningún flujo directamente; se espera la función de IA TRANSFERENCIA (ver `../recursos.md`). · **Inicia**: nada.
- **Lectura**: 2026-11-20. Texto y ruta observados en la configuración.

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| Send Message #1 (177820302493) — primero | Mensaje | «📲 Aquí tienes el QR para realizar tu pago.⏎Puedes escanearlo. ⏎⏎Recuerda por favor *mandarnos comprobante*.» | → Send Message #1 (imagen) |
| Send Message #1 (177820302494) | Imagen | Imagen alojada en el almacén de archivos de la plataforma (host `cdnj1.com`; ruta no registrada). Se supone el código QR de pago; **la imagen no se abrió** | → Actions #1 |
| Actions #1 (177820326077) | Acciones | Pipelines «Add comment» en «CRM VENTAS»: «PAGO POR TRANSFERENCIA» | — |

Interpretación: un único QR para todos los clientes, sin distinguir sede. No se envían datos de cuenta en texto. La verificación del comprobante es humana («#5. TRANSFERENCIA CONFIRMADA»).
