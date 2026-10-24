# Propuesta — entorno de pruebas aislado de n8n

**Fecha**: 2026-10-23 · **Estado**: propuesta (no instalada) · **Origen**: entrevista E4 (`tareas/entrevista-fase2.md`) · **Tarea**: P22

## Punto de partida (E3-E4)
- n8n de TICDS en un VPS (proveedor por confirmar), con automatizaciones funcionando → **producción**. No se modifica: ni workflows, ni credenciales, ni configuración, ni el servidor que lo aloja.
- No existe instalación de pruebas.

## Requisitos del entorno de pruebas
1. **Instancia separada**: su propia base de datos, su propia `N8N_ENCRYPTION_KEY` y su propio usuario propietario. No comparte nada con producción.
2. **Credenciales propias de prueba**: nunca se importan credenciales de producción. Se nombran con prefijo `PRUEBA_` y apuntan a servicios simulados o a un bot/sandbox de LucidBot marcado como tal (nivel 2).
3. **Datos sintéticos**: solo de `pruebas/datos-sinteticos/`; nada de conversaciones ni contactos reales.
4. **Salidas cerradas**: sin envíos a personas reales. Los nodos de envío (correo, WhatsApp, etc.) apuntan a un receptor simulado (webhook local o buzón de prueba).
5. **Workflows como código**: cada workflow se exporta a JSON y se versiona en el repositorio. Los comunes van a `conectores/n8n/workflows/` y los de cada cliente a `clientes/<id>/propuestas/`. Hay que comprobar que la exportación no incluye secretos antes del primer commit.
6. **Separación por cliente**: un proyecto, carpeta o etiqueta por cliente, y credenciales separadas.

## Opciones

| | A. Local en el equipo de trabajo | B. Segunda instancia en el mismo VPS | C. VPS pequeño aparte |
|---|---|---|---|
| Aislamiento de producción | Total | Parcial: comparte CPU, memoria y disco | Total |
| Costo | Ninguno | Ninguno | Mensual |
| Toca el servidor de producción | No | **Sí** (contenedor, puerto y subdominio nuevos) | No |
| Recibir webhooks reales de LucidBot | No sin túnel | Sí | Sí |
| Funciona 24 h | No | Sí | Sí |
| Riesgo | Bajo | Afectar producción por recursos o configuración | Bajo |

**Recomendación**:
- **Ahora, opción A.** Sirve para diseñar y probar workflows con datos sintéticos, y cumple "sin modificar la instalación actual".
- **Más adelante, opción C**, cuando haga falta recibir eventos reales de un bot sandbox.
- **Opción B, no**: supone tocar el servidor de producción.

## Antes de instalar (nada de esto está hecho)
- Autorización expresa para instalar n8n en local. Es software externo, distinto de la regla de Python solo con biblioteca estándar (ADR 0004), y requiere una decisión registrada.
- Elegir cómo instalarlo (Docker o Node.js) según lo que haya en el equipo, y fijar una versión.
- Revisar la licencia de n8n (Sustainable Use License) para este uso. **Sin comprobar.**
- Conocer la versión de n8n de producción, para que las pruebas usen la misma.
- **Paso a producción**: queda fuera de esta propuesta. Requiere el mecanismo de aprobación verificable (ADR 0007, P14), que hoy no existe. Mientras tanto, nada se copia a producción.
