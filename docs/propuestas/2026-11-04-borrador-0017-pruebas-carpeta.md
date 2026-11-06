# 0017 · Pruebas de P-2/P-3 en una carpeta de la cuenta real de Mi Futuro

**Fecha**: 2026-11-04 · **Estado**: aceptada (Henry) · **Cliente**: mi-futuro · **Completa**: ADR 0007 y `docs/politica-autonomia.md`; no sube el nivel ni la etapa.

## Contexto
No existe una cuenta separada de pruebas de LucidBot, y Henry no autoriza contratarla. Henry autorizó crear una carpeta nueva de flujos en la cuenta SupermercadoMiFuturo (Account ID 1207246) y construir en ella los flujos nuevos de P-2/P-3, sin modificar los que atienden a clientes. `politica.py` solo permite `prueba_sandbox` sobre un recurso declarado en `recursos_sandbox`. La etapa máxima sigue siendo 2.

## Decisión
1. Se declara como recurso de prueba **solo la carpeta**, nunca la cuenta 1207246 entera, en dos pasos:
   - para crearla: `lucidbot:1207246:crear-carpeta:PRUEBAS-P2P3-2026-11`. **Autoriza exclusivamente crear la carpeta**; nada se construye dentro con esta entrada;
   - una vez creada, Henry sustituye la entrada por `lucidbot:1207246:carpeta:<id observado>:PRUEBAS-P2P3-2026-11`, con el id que muestre el panel. Solo entonces se construye el flujo mínimo.
2. **Cubre**:
   - con la entrada por id: crear flujos de prueba dentro de esa carpeta, con prefijo `PRUEBA-`. El primero es la sonda mínima: un solo texto, sin campos ni etiquetas;
   - publicar esos flujos **sin conectarlos** a palabras clave, disparadores, secuencias, respaldo ni canales;
   - enviarlos desde la bandeja **solo al contacto de prueba** que indique Henry;
   - apagar y restaurar el bot **solo para ese contacto**, según la ficha (§7 de `clientes/mi-futuro/propuestas/2026-11-04-pruebas-carpeta-cuenta-real.md`);
   - leer, sin cambios, disparadores y secuencias.
3. **No cubre**:
   - modificar flujos existentes, el respaldo, palabras clave, disparadores, secuencias, canales ni ajustes;
   - activar Modo Desarrollo;
   - mensajes a cualquier otro contacto;
   - usar el agente de producción o sus funciones;
   - abrir Ajustes, perfil o Whitelabel;
   - **crear o usar campos personalizados, etiquetas o grupos.** Son recursos de la cuenta: la carpeta solo los ordena y cualquier flujo puede leerlos o cambiarlos (`conocimiento/lucidbot/sintesis-plataforma-api-crm.md:152`; ids de carpeta compartidos entre secciones, ficha §8). Los que necesite P-2/P-3 se piden aparte, recurso por recurso;
   - activar nada para clientes.
4. **Límite aceptado:** la entrada es una autorización registrada y comprobable con `cli.py permitir`, **no una barrera técnica**. Las acciones del navegador no pasan por `politica.py` (`pruebas/test_politica_alcance_carpeta.py`). El destino se verifica por procedimiento antes de cada modificación (skill `construir-en-sandbox`, que solo invoca una persona).

## Reversión
Se quita la entrada de `recursos_sandbox`, conservando las demás. Los flujos de la carpeta se despublican; no se borran sin una decisión de Henry. Se restaura el estado del contacto de prueba.
