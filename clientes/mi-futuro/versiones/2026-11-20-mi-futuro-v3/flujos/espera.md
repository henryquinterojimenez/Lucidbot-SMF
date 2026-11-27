# Flujo «Espera» (carpeta Mi Futuro v3)

- **Id**: 1778579967931 · **Estado**: activo · **Bandeja**: no · **Modificado**: 2026-05-12 · **Nodos**: 5
- **Lo inicia**: «Inicial» (rama A, con `Intentos` mayor que 1). Posiblemente también una función de IA (ver `../recursos.md`).
- **Inicia**: nada.
- **Lectura**: 2026-11-20. Sin cambios frente a `2026-11-01-lectura-v1-v6.md`.

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| Condition #1 (1778579944219) — paso inicial | Condición, 2 ramas | Etiqueta `CEDI.SIMPLE` · etiqueta `MERCADO.SIMPLE` | CEDI → …966976 · Mercado → …988112 · ninguna → …969880 |
| Actions #1 (1778579966976) | Acciones | Asignar conversación a «1A. PENDIENTE CEDI» | → Actions #2 |
| Actions #1 (1778579988112) | Acciones | Asignar a «1B. PENDIENTE MERCADO» | → Actions #2 |
| Actions #1 (1778590969880) | Acciones | Asignar a «1. PENDIENTE GENERAL» | → Actions #2 |
| Actions #2 (1778580001099) | Acciones | Transferir conversación a humano (notifica a administradores) | — |

**No envía ningún mensaje al cliente** (texto leído: no hay nodos de mensaje). Interpretación: la derivación comercial de la rama A es silenciosa para el cliente.
