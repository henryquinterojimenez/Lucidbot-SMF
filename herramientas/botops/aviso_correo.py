"""Aviso de fin de ronda por correo corporativo (H2, H11, T-20261024-61).

Autorización continua de Henry (2026-10-25): al cerrar cada ronda que él autorizó iniciar sale un aviso
(avisar_cierre), solo con el interruptor activo y por estos mismos controles. No autoriza otros correos.

Se integra con Supervisor.avisar() como TransporteAviso: `transporte(asunto, cuerpo, destinatario, huella)`. Antes de conectar:
  - politica.permitir(POLITICA_INTERNA, "aviso_cierre_ronda", mensaje=…) (H11, opción B): remitente
    y destinatario fijos, solo los campos del aviso, sin secretos ni datos que la redacción ocultaría,
    e intento dentro del límite;
  - asunto y cuerpo IDÉNTICOS a los que genera el supervisor desde el registro de la ronda, con el
    aviso en «enviando» (estado persistente en tareas/supervisor/estado.json);
  - ni la clave ni el usuario SMTP pueden aparecer en el asunto o el cuerpo;
  - una marca atómica por ronda e intento (tareas/supervisor/avisos/), la misma que usa el hook.

Resultado de cada intento (no se promete entrega exactamente una vez; SMTP no lo garantiza). Hay como
máximo 3 intentos por ronda: 1 intento inicial y, como mucho, 2 reintentos automáticos.
  - FALLO CONFIRMADO QUE EXIGE CORRECCIÓN, el mensaje no salió y reintentar no lo arregla:
    credenciales rechazadas, TLS o certificado, servidor que no se resuelve, AUTH no admitido, una
    restricción del aviso o de la política (AvisoNoPermitido), un mensaje que no se puede construir,
    o un rechazo permanente (código 5xx) en el saludo, EHLO, AUTH, remitente, destinatario o datos. Lanza
    EnvioRequiereCorreccion: avisar() lo deja en «requiere_correccion» y NO reintenta; otro
    intento exige que la persona lo corrija y lo autorice (supervisor reenviar-aviso);
  - FALLO CONFIRMADO TRANSITORIO, el mensaje no salió: no se pudo conectar, o el servidor respondió
    con un rechazo temporal (4xx). Lanza EnvioNoRealizado y avisar() reintenta dentro del límite;
  - RESULTADO INCIERTO, el servidor pudo aceptarlo sin que llegara la confirmación (corte, tiempo
    agotado o error de red durante o después de enviar los datos): lanza ResultadoIncierto y avisar()
    deja el aviso en «verificar» para conciliación manual (supervisor conciliar-aviso), sin reintentar;
  - ACEPTADO: el servidor respondió 250; se devuelve el Message-ID. Aceptado no es entregado.
Como mucho sale un envío automático por intento; con un resultado incierto puede haber llegado uno
que no consta, y por eso se concilia a mano y solo una decisión explícita permite otro intento.

Variables (proveedor de secretos, ADR 0009; aquí solo se leen sus NOMBRES en los mensajes):
  - BOTOPS_MAIL_FROM y BOTOPS_MAIL_TO: remitente y destinatario (H2);
  - BOTOPS_MAIL_SMTP_HOST, BOTOPS_MAIL_SMTP_PUERTO, BOTOPS_MAIL_USUARIO, BOTOPS_MAIL_CLAVE: servidor,
    puerto, usuario y contraseña (confirmados por Henry el 2026-10-25: mail.ticds.com, 465);
  - BOTOPS_MAIL_NOMBRE (opcional): nombre visible del remitente; solo uno de
    politica.AVISO_NOMBRES_VISIBLES («TIC Digital Services»). Si no está, el From lleva solo la dirección.
  No hay variable de modo TLS: el conector solo usa TLS implícito (SMTP_SSL, el del puerto 465) con
  certificado y nombre del servidor verificados y TLS 1.2 o superior. No admite STARTTLS ni conexiones
  sin cifrar, y ninguna variable lo cambia;
  - BOTOPS_MAIL_ENVIO=activo: interruptor que pone la persona en el archivo local de variables
    cuando apruebe el primer envío real. Se lee solo de ese archivo, no del entorno del proceso, y se
    comprueba en cada envío. Sin él, transporte_configurado() devuelve None y el aviso queda
    «no_configurado»: nada sale.

Las direcciones autorizadas están en politica.py como SHA-256 (AVISO_REMITENTES, AVISO_DESTINOS).
"""
from __future__ import annotations

import os
import re
import smtplib
import socket
import ssl
from email.message import EmailMessage
from email.utils import formataddr, formatdate, make_msgid
from pathlib import Path

from . import politica
from .aislamiento import RAIZ
from .secretos import leer_archivo_env, proveedor_por_defecto
from .supervisor import EnvioNoRealizado, EnvioRequiereCorreccion, ErrorSupervisor, TransporteAviso, huella_cuerpo

DIRECCIONES = ("BOTOPS_MAIL_FROM", "BOTOPS_MAIL_TO")
SMTP = ("BOTOPS_MAIL_SMTP_HOST", "BOTOPS_MAIL_SMTP_PUERTO", "BOTOPS_MAIL_USUARIO", "BOTOPS_MAIL_CLAVE")
NOMBRE_VISIBLE = "BOTOPS_MAIL_NOMBRE"
INTERRUPTOR = "BOTOPS_MAIL_ENVIO"
DESTINO_HOOK = "BOTOPS_AVISO_DESTINO"
_ASUNTO = re.compile(r"^\[TICDS BotOps\] Ronda (R-\d{8}-\d{2}):")
_CORREO = re.compile(r"^[^@\s,;<>]+@[^@\s,;<>]+\.[a-z]{2,}$")
# Al conectar o autenticar: errores de credenciales o configuración que reintentar no arregla.
_CORREGIR_AL_CONECTAR = (smtplib.SMTPAuthenticationError, smtplib.SMTPNotSupportedError, ssl.SSLError,
                         socket.gaierror, UnicodeError, ValueError)


class AvisoNoPermitido(EnvioRequiereCorreccion):
    """Una restricción no se cumple; se detecta antes de conectar, así que el mensaje no salió. No se
    reintenta: hay que corregir la causa."""


class AvisoYaIntentado(Exception):
    """Ya hubo un intento con esta marca: pudo salir. NO deriva de EnvioNoRealizado, así que avisar()
    deja el aviso en «verificar» en vez de reintentar con una marca nueva."""


class ResultadoIncierto(Exception):
    """El servidor pudo aceptar el mensaje sin que llegara la confirmación. NO deriva de
    EnvioNoRealizado: avisar() lo deja en «verificar» para conciliación y no reintenta."""


def _huella(direccion: str) -> str:
    return politica._huella(direccion)


def _corregir_al_conectar(e: Exception) -> bool:
    """Al conectar o autenticar, lo que reintentar no arregla: los tipos de _CORREGIR_AL_CONECTAR,
    cualquier respuesta 5xx del servidor (saludo, EHLO, AUTH) y el SMTPException genérico de smtplib
    («No suitable authentication method found»: ningún mecanismo AUTH compatible)."""
    if isinstance(e, _CORREGIR_AL_CONECTAR):
        return True
    if isinstance(e, smtplib.SMTPResponseException) and isinstance(e.smtp_code, int) and e.smtp_code >= 500:
        return True
    return type(e) is smtplib.SMTPException


def _rechazo_permanente(e: smtplib.SMTPException) -> bool:
    """Respuesta 5xx del servidor: el rechazo es definitivo y reintentar no lo cambia."""
    if isinstance(e, smtplib.SMTPRecipientsRefused):
        codigos = [codigo for codigo, _ in e.recipients.values()]
    else:
        codigos = [getattr(e, "smtp_code", 0)]
    return bool(codigos) and all(isinstance(c, int) and c >= 500 for c in codigos)


def interruptor_activo(raiz: Path = RAIZ) -> bool:
    """El interruptor se lee SOLO del archivo local de variables, que escribe la persona; una variable
    de entorno del proceso no lo activa. Un proceso con el mismo usuario podría editar ese archivo:
    es una puerta de procedimiento, no una garantía."""
    return leer_archivo_env(Path(raiz) / ".env").get(INTERRUPTOR) == "activo"


def comprobar(proveedor=None, interruptor=interruptor_activo) -> dict:
    """Estado de la configuración sin mostrar ningún valor: qué nombres faltan y si las direcciones
    son las autorizadas. No conecta con nada."""
    if proveedor is None:
        proveedor = proveedor_por_defecto()
    faltan = [n for n in DIRECCIONES + SMTP if not proveedor.get(n)]
    remitente, destino = (proveedor.get(n) or "" for n in DIRECCIONES)
    hook = (proveedor.get(DESTINO_HOOK) or "").strip().lower()
    return {
        "faltan": faltan,
        "remitente_autorizado": bool(remitente) and _huella(remitente) in politica.AVISO_REMITENTES,
        "destino_autorizado": bool(destino) and _huella(destino) in politica.AVISO_DESTINOS,
        # El hook de Gmail usa su propia variable; si existe, tiene que ser el mismo destinatario.
        "destino_coincide_con_hook": not hook or hook == destino.strip().lower(),
        # Opcional; si está, tiene que ser uno de los autorizados en la política.
        "nombre_visible_autorizado": (not proveedor.get(NOMBRE_VISIBLE)
                                      or proveedor.get(NOMBRE_VISIBLE) in politica.AVISO_NOMBRES_VISIBLES),
        "envio_activo": interruptor(),
    }


def contexto_tls() -> ssl.SSLContext:
    """TLS verificado desde el inicio de la conexión (implícito, puerto 465): certificado validado con
    los certificados raíz del sistema, nombre del servidor comprobado y TLS 1.2 o superior. Nunca se
    relaja: si el contexto no verifica, se detiene antes de conectar."""
    contexto = ssl.create_default_context()
    contexto.minimum_version = ssl.TLSVersion.TLSv1_2
    if contexto.verify_mode != ssl.CERT_REQUIRED or not contexto.check_hostname:
        raise EnvioRequiereCorreccion("el contexto TLS no verifica certificado y nombre; no se conecta")
    return contexto


class TransporteSMTP(TransporteAviso):
    """TransporteAviso para Supervisor.avisar(): transporte(asunto, cuerpo, destinatario, huella). smtp_ssl es inyectable
    (en las pruebas, un servidor simulado); por defecto smtplib.SMTP_SSL, que cifra desde el primer
    byte y comprueba el certificado contra `host` (server_hostname)."""

    def __init__(self, supervisor, remitente: str, destino: str, host: str, puerto: int, usuario: str,
                 clave: str, smtp_ssl=None, timeout: int = 30, interruptor=interruptor_activo,
                 nombre: str = ""):
        self.s = supervisor
        self.interruptor = interruptor
        self.remitente, self.destino = remitente.strip(), destino.strip()
        self.nombre = (nombre or "").strip()
        self.host, self.puerto, self.usuario, self._clave = host, puerto, usuario, clave
        self.smtp_ssl = smtp_ssl or smtplib.SMTP_SSL
        self.timeout = timeout

    def conectar(self):
        """Conexión TLS implícita y autenticación, sin enviar nada. Lanza EnvioRequiereCorreccion o
        EnvioNoRealizado con solo el tipo de error (nunca la respuesta del servidor ni las credenciales)."""
        conexion = None
        try:
            conexion = self.smtp_ssl(self.host, self.puerto, timeout=self.timeout, context=contexto_tls())
            conexion.login(self.usuario, self._clave)
            return conexion
        except Exception as e:  # noqa: BLE001 - antes de enviar nada ha salido
            if conexion is not None:
                try:
                    conexion.close()
                except Exception:  # noqa: BLE001
                    pass
            if isinstance(e, EnvioNoRealizado):
                raise
            if _corregir_al_conectar(e):
                raise EnvioRequiereCorreccion(f"no salió: credenciales o configuración ({type(e).__name__}); "
                                              "corregir antes de otro intento") from None
            raise EnvioNoRealizado(f"no se pudo conectar ({type(e).__name__})") from None

    def _comprobar(self, asunto: str, cuerpo: str, destinatario: str) -> str:
        # El interruptor se comprueba en cada envío, también si el transporte se construye a mano.
        if not self.interruptor():
            raise AvisoNoPermitido("el envío no está activado por la persona (interruptor apagado)")
        if not _CORREO.match(destinatario.strip().lower()) or destinatario.strip().lower() != self.destino.lower():
            raise AvisoNoPermitido("el aviso solo puede ir al destinatario configurado")
        m = _ASUNTO.match(asunto or "")
        if not m:
            raise AvisoNoPermitido("el asunto debe ser «[TICDS BotOps] Ronda R-AAAAMMDD-NN: …»")
        ronda = m.group(1)
        try:
            aviso = self.s.d["avisos"][ronda]
            esperado, asunto_esperado = self.s.resumen_aviso(ronda), self.s.asunto_aviso(ronda)
        except (KeyError, ErrorSupervisor):
            raise AvisoNoPermitido("el supervisor no tiene ese aviso preparado") from None
        if asunto != asunto_esperado:
            raise AvisoNoPermitido("el asunto no es el que genera el supervisor para esa ronda")
        if aviso.get("estado") != "enviando":
            raise AvisoNoPermitido(f"el aviso de {ronda} no está en «enviando»")
        if cuerpo.replace("\r\n", "\n").strip() != esperado.strip():
            raise AvisoNoPermitido("el cuerpo no es el resumen generado por el supervisor para esa ronda")
        for secreto in (self._clave, self.usuario):
            if secreto and len(secreto) >= 4 and (secreto in cuerpo or secreto in asunto):
                raise AvisoNoPermitido("el aviso contiene un dato de acceso; no se envía")
        # Control central (H11 B): la política decide sobre el mensaje completo que saldría.
        decision = politica.permitir(politica.POLITICA_INTERNA, "aviso_cierre_ronda", mensaje={
            "remitente": self.remitente, "nombre_remitente": self.nombre, "destinatario": self.destino,
            "asunto": asunto, "cuerpo": cuerpo, "ronda": ronda, "intento": aviso.get("intentos")},
            registro=self.s)
        if not decision:
            raise AvisoNoPermitido(f"política del aviso de ronda: {decision.motivo}")
        # Integridad: lo que sale es exactamente lo que avisar() preparó para este intento.
        if not aviso.get("huella_cuerpo") or huella_cuerpo(cuerpo) != aviso["huella_cuerpo"]:
            raise AvisoNoPermitido("el cuerpo no coincide con la huella del resumen preparado")
        # Misma marca que el hook: un solo envío por ronda e intento, venga de donde venga.
        marca = self.s.carpeta / "avisos" / f"{ronda}-intento-{aviso.get('intentos', 0)}.marca"
        marca.parent.mkdir(parents=True, exist_ok=True)
        try:
            os.close(os.open(marca, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            raise AvisoYaIntentado(f"ya se intentó un envío para {ronda} en este intento: hay que verificar") from None
        return ronda

    def mensaje(self, asunto: str, cuerpo: str) -> EmailMessage:
        msg = EmailMessage()
        de = formataddr((self.nombre, self.remitente)) if self.nombre else self.remitente
        msg["From"], msg["To"], msg["Subject"] = de, self.destino, asunto
        msg["Date"] = formatdate(localtime=True)
        msg["Message-ID"] = make_msgid(domain=self.remitente.rsplit("@", 1)[-1])
        msg.set_content(cuerpo)  # solo texto plano: sin HTML ni adjuntos
        return msg

    # Contrato TransporteAviso: el mensaje se construye y su contenido se coteja con la huella ANTES de
    # crear la marca del intento; si algo falla ahí, nada salió y el intento no queda dudoso.
    def construir(self, asunto: str, cuerpo: str, destinatario: str) -> EmailMessage:
        try:
            return self.mensaje(asunto, cuerpo)
        except Exception as e:  # noqa: BLE001 - configuración o datos del aviso inválidos
            raise EnvioRequiereCorreccion(f"no se pudo construir el mensaje ({type(e).__name__})") from None

    def contenido(self, msg: EmailMessage) -> str:
        return msg.get_content()

    def entregar(self, msg: EmailMessage, asunto: str, cuerpo: str, destinatario: str) -> str:
        self._comprobar(asunto, cuerpo, destinatario)
        conexion = self.conectar()
        try:
            rechazados = conexion.send_message(msg, from_addr=self.remitente, to_addrs=[self.destino])
        except (smtplib.SMTPRecipientsRefused, smtplib.SMTPSenderRefused, smtplib.SMTPDataError) as e:
            # Respuesta negativa explícita del servidor: el mensaje no fue aceptado.
            if _rechazo_permanente(e):
                raise EnvioRequiereCorreccion(f"el servidor rechazó el mensaje de forma permanente "
                                              f"({type(e).__name__}); corregir antes de otro intento") from None
            raise EnvioNoRealizado(f"el servidor rechazó el mensaje de forma temporal ({type(e).__name__})") from None
        except Exception as e:  # noqa: BLE001 - corte, tiempo agotado o red: pudo aceptarse
            raise ResultadoIncierto(f"sin confirmación del servidor ({type(e).__name__}); conciliar") from None
        finally:
            try:
                conexion.quit()
            except Exception:  # noqa: BLE001 - tras un 250 el mensaje ya fue aceptado
                pass
        if rechazados:
            # Con un solo destinatario no debería ocurrir; si ocurre, no se sabe qué aceptó el servidor.
            raise ResultadoIncierto("respuesta parcial del servidor; conciliar")
        return msg["Message-ID"]


def transporte_configurado(supervisor, proveedor=None, smtp_ssl=None,
                           interruptor=interruptor_activo) -> TransporteSMTP | None:
    """Transporte listo para avisar(), o None si falta algo o el interruptor no está en «activo».
    Con None, avisar() deja el aviso en «no_configurado» y no sale nada."""
    if proveedor is None:
        proveedor = proveedor_por_defecto()
    estado = comprobar(proveedor, interruptor)
    if estado["faltan"] or not estado["envio_activo"]:
        return None
    return _transporte(supervisor, proveedor, estado, smtp_ssl, interruptor)


def _transporte(supervisor, proveedor, estado, smtp_ssl, interruptor) -> TransporteSMTP | None:
    if not (estado["remitente_autorizado"] and estado["destino_autorizado"] and estado["destino_coincide_con_hook"]
            and estado["nombre_visible_autorizado"]):
        return None
    try:
        puerto = int(proveedor.get("BOTOPS_MAIL_SMTP_PUERTO"))
    except (TypeError, ValueError):
        return None
    return TransporteSMTP(supervisor, proveedor.get("BOTOPS_MAIL_FROM"), proveedor.get("BOTOPS_MAIL_TO"),
                          proveedor.get("BOTOPS_MAIL_SMTP_HOST"), puerto, proveedor.get("BOTOPS_MAIL_USUARIO"),
                          proveedor.get("BOTOPS_MAIL_CLAVE"), smtp_ssl=smtp_ssl, interruptor=interruptor,
                          nombre=proveedor.get(NOMBRE_VISIBLE) or "")


# ── Prueba autorizada (R-20261025-01): se prepara aquí y SOLO se ejecuta con la autorización de Henry ──

class _RegistroSimulado:
    """El registro de la ronda tal como estaría al enviar el primer intento, sin tocar el real."""

    def __init__(self, s, ronda: str):
        self._s, self.d = s, {"avisos": {ronda: {"estado": "enviando", "intentos": 1}}}

    def asunto_aviso(self, ronda):
        return self._s.asunto_aviso(ronda)

    def resumen_aviso(self, ronda):
        return self._s.resumen_aviso(ronda)


def vista_previa(supervisor, ronda: str, remitente: str, destino: str, nombre: str = "") -> dict:
    """Asunto y cuerpo EXACTOS del aviso de prueba, su huella y la decisión de la política sobre el
    primer intento. No lee secretos, no conecta y no cambia el estado: las direcciones se pasan aquí."""
    asunto, cuerpo = supervisor.asunto_aviso(ronda), supervisor.resumen_aviso(ronda)
    decision = politica.permitir(politica.POLITICA_INTERNA, "aviso_cierre_ronda", mensaje={
        "remitente": remitente, "nombre_remitente": nombre, "destinatario": destino, "asunto": asunto,
        "cuerpo": cuerpo, "ronda": ronda, "intento": 1}, registro=_RegistroSimulado(supervisor, ronda))
    return {"asunto": asunto, "cuerpo": cuerpo, "huella_cuerpo": huella_cuerpo(cuerpo),
            "politica": bool(decision), "motivo": decision.motivo}


def probar_conexion(proveedor=None, smtp_ssl=None, interruptor=interruptor_activo) -> dict:
    """Conexión TLS implícita y autenticación SIN enviar nada. Solo devuelve si cada paso funcionó y,
    si no, el tipo de error: nunca valores, respuestas del servidor ni registros de autenticación.
    Control en el código: exige el mismo interruptor que pone la persona (BOTOPS_MAIL_ENVIO=activo en
    el archivo local de variables); sin él no conecta."""
    if not interruptor():
        return {"conexion_tls": False, "autenticacion": False,
                "error": "interruptor apagado: la persona no ha autorizado conectar"}
    if proveedor is None:
        proveedor = proveedor_por_defecto()
    estado = comprobar(proveedor, interruptor=interruptor)
    if estado["faltan"]:
        return {"conexion_tls": False, "autenticacion": False, "error": "faltan variables", "faltan": estado["faltan"]}
    t = _transporte(None, proveedor, estado, smtp_ssl, lambda: False)
    if t is None:
        return {"conexion_tls": False, "autenticacion": False, "error": "configuración no autorizada"}
    conexion = None
    try:
        conexion = t.smtp_ssl(t.host, t.puerto, timeout=t.timeout, context=contexto_tls())
    except Exception as e:  # noqa: BLE001
        return {"conexion_tls": False, "autenticacion": False, "error": type(e).__name__}
    try:
        conexion.login(t.usuario, t._clave)
        return {"conexion_tls": True, "autenticacion": True, "error": None}
    except Exception as e:  # noqa: BLE001
        return {"conexion_tls": True, "autenticacion": False, "error": type(e).__name__}
    finally:
        try:
            conexion.quit()
        except Exception:  # noqa: BLE001
            pass


def avisar_cierre(supervisor, ronda: str, proveedor=None, smtp_ssl=None, interruptor=interruptor_activo) -> dict:
    """Aviso de cierre con la autorización continua de Henry (2026-10-25): una ronda cerrada que él
    autorizó iniciar, un resumen generado desde su registro y por avisar() -> TransporteSMTP -> política.
    Sin transporte (interruptor apagado, variables o direcciones) queda «no_configurado» y local.
    Los límites de intentos, la conciliación de lo incierto y el no reenvío son los de avisar()."""
    r = next((x for x in supervisor.d["rondas"] if x["id"] == ronda), None)
    if not r or r["estado"] != "cerrada":
        raise ErrorSupervisor("el aviso de cierre solo sale de una ronda cerrada")
    if not str(r.get("autorizacion") or "").strip():
        raise ErrorSupervisor("la ronda no consta como autorizada por la persona: no se envía el aviso")
    try:
        t = transporte_configurado(supervisor, proveedor, smtp_ssl=smtp_ssl, interruptor=interruptor)
    except Exception:  # noqa: BLE001 - sin configuración legible no sale nada; el resumen queda local
        t = None
    if t is None:
        return supervisor.avisar(ronda)
    return supervisor.avisar(ronda, t.destino, t)


def enviar_prueba_unica(supervisor, ronda: str, huella_aprobada: str, proveedor=None, smtp_ssl=None,
                        interruptor=interruptor_activo) -> dict:
    """El único aviso de prueba: un solo intento, solo si el cuerpo que se generaría ahora es el que
    Henry aprobó (misma huella), y por avisar() -> TransporteSMTP -> politica (aviso_cierre_ronda)."""
    aviso = supervisor.d["avisos"].get(ronda) or {"estado": "pendiente", "intentos": 0}
    if aviso.get("estado") not in ("pendiente", "no_configurado") or aviso.get("intentos", 0) != 0:
        raise ErrorSupervisor(f"la prueba única exige un aviso sin intentos previos (está «{aviso.get('estado')}»)")
    if huella_cuerpo(supervisor.resumen_aviso(ronda)) != huella_aprobada:
        raise ErrorSupervisor("el cuerpo ya no es el aprobado (cambió la cola); hay que mostrarlo y aprobarlo otra vez")
    if proveedor is None:
        proveedor = proveedor_por_defecto()
    t = transporte_configurado(supervisor, proveedor, smtp_ssl=smtp_ssl, interruptor=interruptor)
    if t is None:
        raise ErrorSupervisor("transporte no configurado (variables, direcciones o interruptor); no se envía")
    return supervisor.avisar(ronda, t.destino, t, max_intentos=1)
