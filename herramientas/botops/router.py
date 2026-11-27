"""Router de tareas en lenguaje natural (ADR 0013, P12).

Convierte un pedido en una ruta: cliente, tipos de tarea, skills, agentes,
modelo propuesto, si se muestra un plan y qué hacer:

  ejecutar   – trabajo autorizado (local, sintético, informes, propuestas):
               se hace sin pedir otra confirmación, aunque sea largo.
  preguntar  – falta información indispensable, el cliente o el alcance son
               ambiguos, o se piden permisos nuevos o un gasto no autorizado.
  bloqueado  – lo pedido choca con una restricción vigente (datos reales,
               etapa de autonomía). Se informa; no se pregunta para saltarlo.

Las acciones externas (publicar, enviar, modificar sistemas reales) nunca se
ejecutan desde aquí: el router separa la parte local que sí se hace y marca la
externa como `requiere_aprobacion`, que pasa por politica.permitir() y ADR 0007.
La clasificación es por palabras clave y determinista; el director puede
corregirla con su criterio, pero no relajar los controles que devuelve.
"""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, field, asdict
from pathlib import Path

from .politica import REQUIEREN_AUTORIZACION, permitir

RAIZ = Path(__file__).resolve().parents[2]

# Crear, diseñar o rediseñar un bot: solo artículos o adjetivos entre el verbo y «bot»,
# para que «haz una auditoría del bot» no cuente como construir.
_CONSTRUIR_BOT = (r"\b(crea|crear|creemos|construi\w*|construy\w*|disen\w*|redisen\w*|arm(a|ar|emos)|"
                  r"mont(a|ar|emos)|hac(er|emos)|haz|desarroll\w*|implement\w*) "
                  r"((un|una|el|la|los|su|mi|del|nuevo|nueva|otro|otra|primer) )*"
                  r"(bot|chatbot|agente de ia|asistente virtual)s?\b")

# Orden = orden del ciclo de trabajo (AGENTS.md §3); define el orden del plan.
# modelo: propuesta de docs/propuestas/modelos-por-tarea.md (P9, aún no aplicada).
TIPOS: dict[str, dict] = {
    "registrar_cliente": dict(claves=[r"(nuevo|registrar|alta de?) cliente"], skill="registrar-cliente",
                              agentes=[], operacion="escritura_local", cliente=False, modelo="sonnet"),
    "registrar_bot": dict(claves=[r"registrar (el |un )?bot", r"nuevo bot"], skill="registrar-bot",
                          agentes=[], operacion="escritura_local", cliente=True, modelo="sonnet"),
    "investigar": dict(claves=[r"investig", r"documentacion", r"swagger", r"que (se puede|permite)",
                               r"capacidades de lucidbot", r"\bvideos?\b", r"youtube", r"skool"],
                       skill="actualizar-conocimiento", agentes=["investigador-lucidbot"],
                       operacion="lectura_documentacion", cliente=False, modelo="sonnet"),
    "inspeccionar": dict(claves=[r"inspeccion", r"comprobar (en|la cuenta)", r"verificar capacidad"],
                         skill="inspeccionar-capacidades", agentes=["investigador-lucidbot"],
                         operacion="lectura_datos", cliente=True, modelo="sonnet", datos_cliente=True),
    "auditar": dict(claves=[r"audit", r"revis\w* (las )?conversaciones", r"chats?\b"],
                    skill="auditar-conversaciones", agentes=["auditor-conversacional"],
                    operacion="lectura_datos", cliente=True, modelo="sonnet", compleja=True, datos_cliente=True),
    "sentimiento": dict(claves=[r"sentimiento", r"frustraci", r"calidad de (la )?atencion", r"satisfaccion"],
                        skill=None, agentes=["analista-sentimiento-calidad"], operacion="lectura_datos",
                        cliente=True, modelo="sonnet", datos_cliente=True),
    "segmentacion": dict(claves=[r"segment", r"\bcrm\b", r"etiquet", r"embudo"], skill=None,
                         agentes=["analista-crm-segmentacion"], operacion="escritura_local",
                         cliente=True, modelo="sonnet", datos_cliente=True),
    "comercial": dict(claves=[r"ventas", r"pedidos", r"recompra", r"linea base", r"campana", r"conversion"],
                      skill=None, agentes=["analista-comercial"], operacion="lectura_datos",
                      cliente=True, modelo="sonnet", datos_cliente=True),
    "integracion": dict(claves=[r"\bn8n\b", r"webhook", r"siesa", r"conector", r"integraci"],
                        skill=None, agentes=["integrador-n8n"], operacion="escritura_local",
                        cliente=False, modelo="sonnet", compleja=True),
    "construir_bot": dict(claves=[_CONSTRUIR_BOT, r"\b(bot|chatbot) (nuevo|desde cero)\b",
                                  r"\bredisen\w* (del |de los |el |los |un |una )?(bot|chatbot|agente)",
                                  r"\borquest\w* (el |los |cada |un |una )?(bot|chatbot)"],
                          skill="construir-bot", agentes=["arquitecto-bot"], operacion="escritura_local",
                          cliente=True, modelo="opus", compleja=True),
    "proponer": dict(claves=[r"propon", r"propuesta", r"mejora", r"optimiz", r"\bprompt", r"flujo"],
                     skill="proponer-mejora", agentes=["optimizador-prompts-flujos"],
                     operacion="escritura_local", cliente=True, modelo="sonnet", compleja=True),
    "probar": dict(claves=[r"\bprob(ar|a)\b", r"\bprueba (la|el|esta|esa)\b", r"evalu", r"\bvalid"],
                   skill="probar-propuesta",
                   agentes=["evaluador-independiente"], operacion="prueba_sintetica",
                   cliente=True, modelo="opus"),
    "informe": dict(claves=[r"informe", r"reporte", r"resumen (para|del|de la)"], skill="informar",
                    agentes=[], operacion="escritura_local", cliente=True, modelo="sonnet"),
    "publicar": dict(claves=[r"publica", r"aplica\w* (el cambio|la propuesta|en el bot)",
                             r"modifica\w* (el|los) bots?", r"activa\w* (la |el )?(campana|flujo|bot)",
                             r"cambia\w* (el|los) bots?"],
                     skill="preparar-publicacion", agentes=["gestor-versiones", "evaluador-independiente"],
                     operacion="publicacion", cliente=True, modelo="opus", compleja=True,
                     skill_persona=True),
    "enviar": dict(claves=[r"\benvi", r"\bmanda", r"notifica", r"escrib\w* a (los )?clientes",
                           r"comunica\w* (a|al) "],
                   skill=None, agentes=["director"], operacion="envio_mensaje", cliente=True,
                   modelo="sonnet"),  # el director redacta el borrador; nadie envía
    "revertir": dict(claves=[r"\brev(i)?ert", r"deshacer", r"volver a la version"], skill="revertir",
                     agentes=["gestor-versiones"], operacion="escritura_externa", cliente=True, modelo="opus",
                     skill_persona=True),
    "traspaso": dict(claves=[r"traspaso", r"handoff"], skill="traspaso", agentes=[],
                     operacion="escritura_local", cliente=False, modelo="sonnet"),
}

_ANALISIS = {"sentimiento", "segmentacion", "comercial"}
ORDEN_MODELO = {"haiku": 0, "sonnet": 1, "opus": 2}

# Permisos nuevos o gasto: siempre se pregunta (E12).
_PERMISOS_O_GASTO = re.compile(
    r"\b(instal\w*|conect\w* (con|a|la|el)|plugin|suscrib\w*|comprar|pagar|contratar|gastar|"
    r"api key|clave de api|token|credencial\w*|acceso nuevo|dar acceso)\b")
# Integración de un cliente sin nombrarlo: se pregunta cuál (AGENTS.md §2.1).
_DE_UN_CLIENTE = re.compile(r"\b(del|de un|de una|para el|para un|para una) (cliente|bot)\b|"
                            r"\b(bot|crm|tienda|siesa|cuenta) (de|del) (un |una |el |la )?cliente\b")
_DATOS_REALES = re.compile(
    r"\b(datos|conversaciones|chats|exportaci\w*|clientes|pedidos) reales\b|\bproduccion\b")


def normalizar(texto: str) -> str:
    sin_tildes = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", sin_tildes.lower()).strip()


def clientes_disponibles(raiz: Path = RAIZ) -> list[str]:
    carpeta = raiz / "clientes"
    return sorted(p.name for p in carpeta.iterdir()
                  if p.is_dir() and not p.name.startswith(("_", ".")) and (p / "politica.json").is_file())


def _alias(cliente: str) -> list[str]:
    return [cliente, cliente.replace("-", " "), cliente.replace("-", "")]


def detectar_clientes(texto_norm: str, clientes: list[str]) -> list[str]:
    return [c for c in clientes
            if any(re.search(rf"\b{re.escape(a)}\b", texto_norm) for a in _alias(c))]


@dataclass
class Ruta:
    pedido: str
    cliente: str | None
    tipos: list[str] = field(default_factory=list)
    skills: list[str] = field(default_factory=list)
    agentes: list[str] = field(default_factory=list)
    modelo_propuesto: str | None = None
    mostrar_plan: bool = False
    accion: str = "ejecutar"
    preguntas: list[str] = field(default_factory=list)
    requiere_aprobacion: list[str] = field(default_factory=list)
    restricciones: list[str] = field(default_factory=list)

    def a_dict(self) -> dict:
        return asdict(self)


def enrutar(pedido: str, clientes: list[str] | None = None,
            politicas: dict[str, dict] | None = None, raiz: Path = RAIZ) -> Ruta:
    """Clasifica `pedido`. `clientes` y `politicas` se inyectan en pruebas."""
    texto = normalizar(pedido)
    if clientes is None:
        clientes = clientes_disponibles(raiz)
    tipos = [t for t, d in TIPOS.items() if any(re.search(k, texto) for k in d["claves"])]
    # "propuesta" también aparece en "prueba la propuesta" / "publica la propuesta":
    # si hay un verbo más específico, la propuesta es el objeto, no la tarea.
    if "proponer" in tipos and ({"probar", "publicar"} & set(tipos)) and not re.search(r"propon|mejora|optimiz", texto):
        tipos.remove("proponer")
    # En investigación o integración, "etiquetas", "pedidos" o "ventas" son el tema,
    # no un análisis aparte, salvo que se pida analizar o medir de forma explícita.
    if {"investigar", "integracion"} & set(tipos) and not re.search(r"analiz|medi[rd]|segmenta\b", texto):
        tipos = [t for t in tipos if t not in _ANALISIS]
    mencionados = detectar_clientes(texto, clientes)
    cliente = mencionados[0] if len(mencionados) == 1 else None
    ruta = Ruta(pedido=pedido, cliente=cliente, tipos=tipos)

    if not tipos:
        ruta.accion = "preguntar"
        ruta.preguntas.append("¿Qué resultado esperas? No identifico el tipo de tarea.")
        return ruta
    if len(mencionados) > 1:
        ruta.accion = "preguntar"
        ruta.preguntas.append(f"El pedido menciona varios clientes ({', '.join(mencionados)}); "
                              "cada tarea trabaja con uno solo. ¿Con cuál empiezo?")
        return ruta
    de_cliente = bool(_DE_UN_CLIENTE.search(texto)) and "integracion" in tipos
    if cliente is None and (de_cliente or any(TIPOS[t]["cliente"] for t in tipos)):
        ruta.accion = "preguntar"
        ruta.preguntas.append(f"¿Para qué cliente? Disponibles: {', '.join(clientes) or 'ninguno'}.")
        return ruta

    for t in tipos:
        d = TIPOS[t]
        if d["skill"] and d["skill"] not in ruta.skills:
            ruta.skills.append(d["skill"])
        ruta.agentes += [a for a in d["agentes"] if a not in ruta.agentes]
    ruta.modelo_propuesto = max((TIPOS[t]["modelo"] for t in tipos), key=ORDEN_MODELO.get)
    ruta.mostrar_plan = len(tipos) > 1 or any(TIPOS[t].get("compleja") for t in tipos)

    # Controles de acciones externas: nunca se ejecutan desde el router.
    politica = (politicas or {}).get(cliente) if cliente else None
    if cliente and politica is None and politicas is None:
        from .aislamiento import cargar_politica
        politica = cargar_politica(cliente)
    for t in tipos:
        op = TIPOS[t]["operacion"]
        if op in REQUIEREN_AUTORIZACION:
            motivo = permitir(politica, op).motivo if politica else "sin política de cliente"
            ruta.requiere_aprobacion.append(f"{t} ({op}): se prepara, no se ejecuta — {motivo}; "
                                            "requiere aprobación verificable (ADR 0007)")
    if ruta.requiere_aprobacion and all(TIPOS[t]["operacion"] in REQUIEREN_AUTORIZACION for t in tipos):
        # Solo hay parte externa: se puede preparar (paquete/borrador), nada más.
        ruta.restricciones.append("Solo se prepara el borrador o paquete; preparar no equivale a enviar ni publicar")

    for t in tipos:
        if TIPOS[t].get("skill_persona"):
            # disable-model-invocation: la skill la invoca una persona, no un agente.
            ruta.restricciones.append(f"La skill {TIPOS[t]['skill']} solo la invoca una persona")

    if _DATOS_REALES.search(texto):
        ruta.accion = "bloqueado"
        ruta.restricciones.append("Restricción vigente (E9): solo datos sintéticos hasta resolver el "
                                  "tratamiento de datos reales (U20)")
    elif any(TIPOS[t].get("datos_cliente") for t in tipos):
        ruta.restricciones.append("Se trabaja con datos sintéticos (E9); los datos reales del cliente "
                                  "no se procesan hasta resolver U20")
    if _PERMISOS_O_GASTO.search(texto):
        ruta.accion = "preguntar" if ruta.accion != "bloqueado" else ruta.accion
        ruta.preguntas.append("El pedido implica permisos nuevos, conexiones o gasto: ¿lo autorizas "
                              "explícitamente, con su alcance?")
    return ruta
