# 0009 · Secretos y datos privados entre computadores

**Fecha**: 2026-10-23 · **Estado**: aceptada (primera etapa) · **configuración PENDIENTE** hasta que una persona cree `.env.example`, ajuste `settings.json` y pasen las pruebas (incluida `Plantilla`, hoy omitida) · **Origen**: entrevista E6 (`tareas/entrevista-fase2.md`)

## Decisión
1. **Secretos**: Henry los configura a mano en el `.env` de cada computador autorizado. Cada equipo tiene **solo** las credenciales que necesita. No se usa gestor de contraseñas por ahora.
2. `.env` está excluido de Git y **no se copia** a documentos, chats, registros ni carpetas sincronizadas.
3. `.env.example` contiene solo nombres de variables y valores ficticios. Su creación está pendiente de una persona: `docs/propuestas/configuracion-secretos.md`.
4. **Datos privados de clientes** (conversaciones, exportaciones): solo en el **computador principal**, fuera de Git. Para analizarlos desde otro equipo, antes se define un acceso o una transferencia segura.
5. **Respaldo y recuperación** de los datos privados: pendiente (P24). **GitHub no es el respaldo.**

## Estructura para un gestor de secretos futuro (implementada)
- Los conectores obtienen credenciales solo con `aislamiento.credencial()`, que consulta un **proveedor** (`herramientas/botops/secretos.py`).
- El proveedor actual busca primero en las variables del proceso y después en `.env`. `BOTOPS_SECRETOS` elige el origen (`env` o `entorno`).
- Para añadir un gestor (Bitwarden, 1Password, Vault…) basta con crear un proveedor nuevo y registrarlo en `ORIGENES`. No cambian agentes, skills, conectores ni el prefijo por cliente (`MIFUTURO_`).
- Pruebas: `pruebas/test_secretos.py`. Comprueban la prioridad del proceso, el prefijo por cliente y que los errores no muestran valores.

## Consecuencias
- El traspaso entre computadores (R3) lleva por Git el estado, las decisiones y las tareas, pero nunca secretos ni datos privados.
- Un computador secundario no puede auditar conversaciones hasta que exista el mecanismo de acceso o transferencia (P24).
