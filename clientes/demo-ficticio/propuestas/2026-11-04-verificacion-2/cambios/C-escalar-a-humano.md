# C-escalar-a-humano (hallazgo 2, demo-06)

Solo papel. Nodo real desconocido.

## Antes (demo-06)
Cliente: «Quiero hablar con una persona, por favor» / Bot: «¡Con gusto! ¿Qué producto deseas?» (repetida tras «Una PERSONA»).

## Después
Bot: «Claro, te paso con una persona del equipo. Dejo tu conversación lista para que un asesor te atienda por este mismo chat.»

Lógica: 1) reconocer la intención (por comprobar); 2) acción «Transferir conversación a humano» (documentada); 3) etiqueta `pendiente-asesor`; 4) no preguntar producto ni prometer tiempo.
