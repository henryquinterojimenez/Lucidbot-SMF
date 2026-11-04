# Propuesta: alta de la cuenta de pruebas de LucidBot (H29)

- **Cliente:** mi-futuro · **Tarea:** T-20261101-05 · **Fecha:** 2026-11-04
- **Estado:** propuesta pendiente de decisión. **La cuenta de pruebas no existe** y Henry no ha autorizado crearla ni contratarla (2026-11-04). No es un recurso disponible. `politica.json` y `bots.json` no cambian; si se decide, los edita Henry (el hook impide que lo haga Claude).
- Los datos de cuenta que llegaron el 2026-11-04 (nombre y Account ID) son los de la cuenta de **producción** de Mi Futuro. No se registraron.
- **Pendiente:** el identificador de la cuenta (`<ID-CUENTA-PRUEBAS>`), solo si Henry decide crear una cuenta (§0, opción C).

## 0. Opciones de prueba según la documentación recopilada (2026-11-04)

| Opción | Fuente | ¿Aísla a los clientes? | Límites | Coste confirmado |
|---|---|---|---|---|
| A. Modo Desarrollo en la cuenta de Mi Futuro | H-8899646 (`conocimiento/lucidbot/cobertura-2026-10-25.md:167`) | **No**: el bot deja de responder a todos los clientes mientras está activo | Excluida por Henry | — |
| B. Rama de prueba dentro de la cuenta de Mi Futuro: flujos duplicados, condición por contacto o teléfono de prueba y chat web | Vídeos `2GXEkvGrmfY` [16:15-20:18] y `stHD9yO6cgA` [07:00-10:34]; Duplicar R2-13; WebChat H-9508895 | **Parcial**: la condición tiene que ir al inicio de «Inicial», que es el flujo de respaldo de todos los mensajes. Comparte el retraso de respuesta, la integración de OpenAI, los campos, las etiquetas y los asesores | Exige modificar y publicar producción, que H29 excluye. Un error en la condición afecta a clientes reales | Sin coste de plataforma; consume saldo de OpenAI |
| C. Segunda cuenta o bot («Crear Nuevo Bot») | Panel, observado el 2026-11-04; precio en `ecosistema/lucidbot.md:87-89` | **Sí** | Henry decide antes de crearla | **No confirmado.** Público: 44 USD/mes hasta 20.000 contactos (comercial, no factura). No hay prueba gratuita documentada; los planes FREE o de prueba solo aparecen en la API y en la marca blanca |
| D. Simulación local, sin LucidBot | Repositorio | Sí | No demuestra ninguna capacidad de LucidBot (C-1 a C-14) ni el comportamiento real | 0 |

**Conclusión:** con los recursos actuales **ninguna opción permite probar de forma aislada el comportamiento en LucidBot**.
- B es la única sin coste de plataforma, pero no está aislada y requiere autorizar cambios en producción.
- C aísla, pero su coste no está confirmado.

## 1. Cambio en `clientes/mi-futuro/politica.json`

Una sola línea; el resto del archivo no cambia:

```diff
-  "recursos_sandbox": [],
+  "recursos_sandbox": ["<ID-CUENTA-PRUEBAS>"],
```

`recursos_sandbox` es una lista de cadenas. `permitir … prueba_sandbox --recurso <id>` compara la cadena exacta (`herramientas/botops/politica.py:117`).

## 2. Entrada en `clientes/mi-futuro/bots.json`

```json
{
  "cliente": "mi-futuro",
  "bots": [
    {
      "id": "<ID-CUENTA-PRUEBAS>",
      "nombre": "<nombre de la cuenta en el selector de LucidBot>",
      "canales": ["chat web de pruebas"],
      "entorno": "sandbox",
      "proposito": "Pruebas aisladas de la alternativa sencilla P-2/P-3 con datos y horario sintéticos; sin contactos reales ni canales de Mi Futuro",
      "acceso": {"api": "pendiente", "panel": "pendiente"},
      "registrado": "AAAA-MM-DD",
      "fuente": "usuario"
    }
  ]
}
```

- El `id` tiene que ser **la misma cadena** que en `recursos_sandbox`.
- No se escribe ninguna clave, token ni Account ID.

## 3. Decisión que acompaña el cambio (`docs/decisiones/0017-…`)

Basta con dejar constancia de:

- quién decide;
- la fecha;
- que la cuenta es solo de pruebas;
- su coste;
- que no tiene contactos reales ni canales de Mi Futuro;
- que la autorización de H29 (construir flujos, enviar mensajes sintéticos y actuar como asesor) **no incluye producción**.

## 4. Lo que hace Henry en la cuenta de pruebas (zona prohibida para agentes, incidente §7.3)

- **Clave de OpenAI:** en el panel de la cuenta de pruebas, normalmente en *Ajustes > Integraciones*. La ubicación exacta no está comprobada y el agente no la abre.
- **Usuario asesor:** en *Ajustes > Administradores*.
- **Modo Desarrollo:** en *Ajustes > General*, si quieres que el bot responda solo a los administradores. **Nunca en Mi Futuro.**

## 5. Comprobaciones antes de construir o enviar nada

Las hace el agente cuando Henry indique la cuenta:

1. `python herramientas/botops/cli.py permitir mi-futuro prueba_sandbox --recurso <ID-CUENTA-PRUEBAS>` → debe dar PERMITIDO.
2. **Identidad:** el nombre de la cuenta en el selector coincide con el de `bots.json`. Se lee en la cabecera del panel, sin abrir Ajustes.
3. **Separación de producción:** el `acc` de la URL del panel es distinto del de Mi Futuro, y la cuenta no tiene contactos ni conversaciones reales. Se comprueba en las pantallas de contactos y chat.
   - Los canales están en *Ajustes > Canales*, que es zona prohibida. Henry confirma que la cuenta solo tiene el chat web de pruebas, sin WhatsApp ni Instagram de Mi Futuro.
4. Si falla cualquiera de las tres, no se construye ni se envía nada y se informa a Henry.
