# Ficha — <nombre> (<propietario/repositorio>)

- **Fecha de revisión**: AAAA-MM-DD · **Revisó**: <agente o persona>
- **Uso evaluado**: <para qué la queremos, con qué cliente o si es común>
- **Estado**: <estado del catálogo>
- Leyenda: **[C]** verificado leyendo el código · **[D]** tomado de su documentación, no ejecutado

## 1. Procedencia y responsable
URL, propietario o mantenedor, actividad (fecha del último cambio, incidencias abiertas) y canal para reportar fallos.

## 2. Licencia y compatibilidad
Licencia exacta y archivo donde está. ¿Permite nuestro uso (interno, comercial, para clientes)? Si es incompatible, se descarta con su motivo. Si es ambigua o falta, queda *pendiente de aclaración*.

## 3. Versión
Versión, commit completo (40 caracteres) o hash verificable del paquete, y fecha de publicación.

## 4. Dependencias, hooks y scripts de instalación
Qué instala, qué se ejecuta al instalar o al iniciar sesión y si se descargan o ejecutan scripts remotos. Cómo fijar las versiones de las dependencias.

## 5. Permisos, credenciales y destinos de datos
| Dato | Destino (a quién) | Para qué | ¿Se puede desactivar? | Evidencia |
|---|---|---|---|---|

También: credenciales y variables que lee, archivos que escribe y permisos de Claude Code que necesita.

## 6. Hallazgos y limitaciones
| # | Hallazgo | Gravedad | Evidencia |
|---|---|---|---|

## 7. Prueba en entorno separado
Carpeta fuera del repositorio, datos sintéticos, sin credenciales de producción, resultado de la prueba.

## 8. Reversión
Cómo volver a la versión anterior o desinstalar, y qué archivos o cachés quedan y cómo se limpian.

## 9. Recomendación
Apta / apta con condiciones / no apta, con las condiciones. Recordatorio: una revisión favorable es «evaluada para este uso y esta versión», no «seguridad garantizada».

## 10. Aprobación (solo la escribe la persona que aprueba)
| Fecha | Versión y commit | Usos o clientes aprobados | Aprobó |
|---|---|---|---|

## Historial de actualizaciones
| Fecha | De → a | Cambios revisados | Pruebas | Aprobó |
|---|---|---|---|---|
