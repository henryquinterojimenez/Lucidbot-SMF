---
description: Audita los últimos tres meses del chatbot LucidBot de un cliente y entrega diagnóstico y plan de mejora
argument-hint: <carpeta-del-cliente>
---

Audita el chatbot LucidBot del cliente: clientes/$ARGUMENTS

Si "$ARGUMENTS" está vacío o la carpeta clientes/$ARGUMENTS no existe, no
hagas nada más: lista las carpetas de clientes/ y pregúntame cuál auditar.

1. Lee CLAUDE.md y AGENTS.md de la raíz: sus reglas prevalecen. Luego lee
   completo docs/auditoria/AUDITORIA_LUCIDBOT_TRIMESTRAL_CLAUDE_CODE.md: es la
   especificación de la auditoría. Cumple sus reglas (sección 3).

2. MODO SOLO LECTURA sobre LucidBot: no modifiques prompts, flujos,
   etiquetas, asignaciones, contactos ni conversaciones; no envíes mensajes.
   No hagas push a ningún remoto.

3. Aislamiento: usa ÚNICAMENTE los datos de clientes/$ARGUMENTS/. No leas
   datos, prompts ni credenciales de otro cliente.

4. Credenciales: de los .env lista solo los NOMBRES de las variables; no
   imprimas ni copies valores a ningún archivo. Los scripts cargan el .env al
   ejecutarse. Si el cliente tiene su propio .env, usa ese. Si las
   credenciales están en el .env de la raíz, usa solo las variables de este
   cliente; si no es inequívoco cuáles son, pregúntame antes de continuar.

5. Código: antes de escribir, revisa conectores/, herramientas/ y motores/ y
   reutiliza lo que exista para LucidBot. El código nuevo va en esas carpetas,
   parametrizado por cliente, y sus pruebas en pruebas/. Nunca dentro de
   clientes/.

6. Salidas: clientes/$ARGUMENTS/auditoria/<AAAA-MM>/ con su propio HANDOFF.md.
   En el HANDOFF.md de la raíz deja solo una línea con el enlace.

7. Si ya existe una auditoría con HANDOFF.md en ese cliente, léelo y continúa
   desde ahí. Si no, ejecuta F0: crea la carpeta, diligencia VARIABLES.md con
   lo que haya en la carpeta del cliente y determina el periodo real (los
   tres últimos meses completos con conversaciones).

8. Al terminar F0 muéstrame: variables en POR VERIFICAR, vía de acceso a los
   datos disponible (sección 5.1), periodo propuesto y lo que necesitas de mí.
   Detente en la puerta de aprobación.

9. Con mi aprobación, avanza fase por fase. Detente en cada [APROBACIÓN] y
   ante cualquier duda. Al cerrar cada fase: pruebas en verde, commit local
   con el identificador de la fase y HANDOFF.md de la auditoría actualizado.

10. Entrega el informe con la estructura de la sección 9 y verifica uno por
    uno los criterios de la sección 10.

No presentes estimaciones como resultados ni hipótesis como hallazgos.
Responde en español.
