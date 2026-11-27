# Flujo «FLUJO VENTAS» (Mi Futuro v3 / DIVISION)

- **Id**: 1778200461069 · **Estado**: activo · **Bandeja**: no · **Modificado**: 2026-08-09 · **Nodos**: 8
- **Lo inicia**: ningún flujo directamente; se espera la función de IA VENTA (ver `../recursos.md`).
- **Inicia**: nada.
- **Lectura**: 2026-11-20. Texto y ruta observados en la configuración.

| Paso (id) | Tipo | Contenido | Salidas |
|---|---|---|---|
| Actions #2 (1780556645987) — paso inicial | Acciones | **OpenAI**: gpt-5.4-mini, entrada `{{ai.queued.messages}}`, salida `Respuesta2`, recordar sí, temperatura 0,4, 250 tokens, sin herramientas. Prompt abajo | → Send Message #1 (por «Continuar») |
| Send Message #1 (1780556652110) | Mensaje | `{{Respuesta2}}` | → Actions #1 (…48922) |
| Actions #1 (1778200648922) | Acciones | Pipelines «Add contact to pipeline»: embudo 713045 («CRM VENTAS»), etapa 2, `open`, título «Oportunidad de compra {{Id_CRM}}», campo del embudo 237069 = `{{Sede}}` · Transferir a humano (notifica) · Marcar conversación como continuación | → Condition #1 |
| Condition #1 (177820089093) | Condición, 2 ramas | `Sede` contiene «Mercado» · `Sede` contiene «CEDI» | Mercado → …094 · CEDI → …095 · **ninguna: sin salida** |
| Actions #1 (177820089094) | Acciones | Round Robin sobre el equipo 1477 («2. MERCADO»), reasignar si no hay respuesta en 60 | Éxito → …892742 |
| Actions #1 (177820089095) | Acciones | Round Robin sobre el equipo 1714 («2. CEDI») | Éxito → …916263 |
| Actions #1 (1778200892742) | Acciones | Pipelines «Assign to admins» 1477 (misma tarjeta) · Transferir a humano | — |
| Actions #1 (1778200916263) | Acciones | Pipelines «Assign to admins» 1714 · Transferir a humano | — |

## Prompt de la acción OpenAI (literal, completo)

> Eres una IA encargada simplemente de responder a la peticion del usuario de  la siguiente manera:
>
> - Si el usuario envia una lista de productos, si el usuario dice que quiere ciertos productos, debes responder:
> "En unos momentos le asigno a un asesor para que confirme su pedido, porfa avisenos si desea algo mas"
>
> - Si el usuario pregunta si hay disponibilidad de un producto, responde:
> "Ya le confirmamos si hay, un asesor le respondera pronto"
>
> - Si no es ninguno de los anteriores, depende del mensaje del usuario, pero afirmale que un asesor se va a conectar para ayudarle.

## Observaciones (interpretación)
- Este flujo se alcanza desde la rama B de «Inicial», es decir, **sin sede elegida**: con `Sede` vacío no se cumple ninguna rama y la conversación queda en humano con la tarjeta creada pero **sin equipo asignado**. El prompt B dice que «el flujo VENTA… solicitará la información necesaria»; este flujo no pregunta nada.
- Promete «un asesor» y «ya le confirmamos»; no da plazo.
