"""Aviso de fin de ronda por correo corporativo (H2, H11, T-20261024-61). Preparado; NO envía todavía.

Se integra con Supervisor.avisar() como `transporte(asunto, cuerpo, destinatario)`. Antes de conectar:
  - politica.permitir(POLITICA_INTERNA, "aviso_cierre_ronda", mensaje=…) (H11, opción B): remitente
    y destinatario fijos, solo los campos del aviso, sin secretos ni datos que la redacción ocultaría,
    e intento dentro del límite;
  - asunto y cuerpo IDÉNTICOS a los que genera el supervisor desde el registro de la ronda, con el
    aviso en «enviando» (estado persistente en tareas/supervisor/estado.json);
  - ni la clave ni el usuario SMTP pueden aparecer en el asunto o el cuerpo;
  - una marca atómica por ronda e intento (tareas/supervisor/avisos/), la misma que usa el hook.

Resultado de cada intento (no se promete entrega exactamente una vez; SMTP no lo garantiza):
  - FALLO CONFIRMADO, el mensaje no fue aceptado: no se pudo conectar o autenticar, el servidor
    rechazó remitente o destinatario, o respondió con un error a los datos (SMTPDataError). Lanza
    EnvioNoRealizado y avisar() puede reintentar con un intento nuevo;
  - RESULTADO INCIERTO, el servidor pudo aceptarlo sin que llegara la confirmación (corte, tiempo
    agotado o error de red durante o después de enviar los datos): lanza ResultadoIncierto y avisar()
    deja el aviso en «verificar» para conciliación manual, sin reintentar;
  - ACEPTADO: el servidor respondió 250; se devuelve el Message-ID. Aceptado no es entregado.
Como mucho sale un envío automático por intento; con un resultado incierto puede haber llegado uno
que no consta, y por eso se concilia a mano antes de cualquier otro.

Variables (proveedor de secretos, ADR 0009; aquí solo se leen sus NOMBRES en los mensajes):
  - BOTOPS_MAIL_FROM y BOTOPS_MAIL_TO: remitente y destinatario (H2);
  - BOTOPS_MAIL_SMTP_HOST, BOTOPS_MAIL_SMTP_PUERTO, BOTOPS_MAIL_USUARIO, BOTOPS_MAIL_CLAVE: dependen
    del proveedor, pendiente de confirmar (docs/propuestas/aviso-correo.md);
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
import ssl
from email.message import EmailMessage
from email.utils import formatdate, make_msgid
from pathlib import Path

from . import politica
from .aislamiento import RAIZ
from .secretos import leer_archivo_env, proveedor_por_defecto
from .supervisor import EnvioNoRealizado, ErrorSupervisor

DIRECCIONES = ("BOTOPS_MAIL_FROM", "BOTOPS_MAIL_TO")
SMTP = ("BOTOPS_MAIL_SMTP_HOST", "BOTOPS_MAIL_SMTP_PUERTO", "BOTOPS_MAIL_USUARIO", "BOTOPS_MAIL_CLAVE")
INTERRUPTOR = "BOTOPS_MAIL_ENVIO"
DESTINO_HOOK = "BOTOPS_AVISO_DESTINO"
_ASUNTO = re.compile(r"^\[TICDS BotOps\] Ronda (R-\d{8}-\d{2}):")
_CORREO = re.compile(r"^[^@\s,;<>]+@[^@\s,;<>]+\.[a-z]{2,}$")


class AvisoNoPermitido(EnvioNoRealizado):
    """Una restricción no se cumple; se detecta antes de conectar, así que el mensaje no salió."""


class AvisoYaIntentado(Exception):
    """Ya hubo un intento con esta marca: pudo salir. NO deriva de EnvioNoRealizado, así que avisar()
    deja el aviso en «verificar» en vez de reintentar con una marca nueva."""


class ResultadoIncierto(Exception):
    """El servidor pudo aceptar el mensaje sin que llegara la confirmación. NO deriva de
    EnvioNoRealizado: avisar() lo deja en «verificar» para conciliación y no reintenta."""


def _huella(direccion: str) -> str:
    return politica._huella(direccion)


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
        "envio_activo": interruptor(),
    }


class TransporteSMTP:
    """transporte(asunto, cuerpo, destinatario) para Supervisor.avisar(). smtp_ssl es inyectable
    (en las pruebas, un servidor simulado); por defecto smtplib.SMTP_SSL con verificación TLS."""

    def __init__(self, supervisor, remitente: str, destino: str, host: str, puerto: int, usuario: str,
                 clave: str, smtp_ssl=None, timeout: int = 30, interruptor=interruptor_activo):
        self.s = supervisor
        self.interruptor = interruptor
        self.remitente, self.destino = remitente.strip(), destino.strip()
        self.host, self.puerto, self.usuario, self._clave = host, puerto, usuario, clave
        self.smtp_ssl = smtp_ssl or smtplib.SMTP_SSL
        self.timeout = timeout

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
            esperado, asunto_esperado = self.s.resumen(ronda), self.s.asunto_aviso(ronda)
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
            "remitente": self.remitente, "destinatario": self.destino, "asunto": asunto,
            "cuerpo": cuerpo, "ronda": ronda, "intento": aviso.get("intentos")}, registro=self.s)
        if not decision:
            raise AvisoNoPermitido(f"política del aviso de ronda: {decision.motivo}")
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
        msg["From"], msg["To"], msg["Subject"] = self.remitente, self.destino, asunto
        msg["Date"] = formatdate(localtime=True)
        msg["Message-ID"] = make_msgid(domain=self.remitente.rsplit("@", 1)[-1])
        msg.set_content(cuerpo)  # solo texto plano: sin HTML ni adjuntos
        return msg

    def __call__(self, asunto: str, cuerpo: str, destinatario: str) -> str:
        self._comprobar(asunto, cuerpo, destinatario)
        msg = self.mensaje(asunto, cuerpo)
        conexion = None
        try:
            conexion = self.smtp_ssl(self.host, self.puerto, timeout=self.timeout,
                                     context=ssl.create_default_context())
            conexion.login(self.usuario, self._clave)
        except Exception as e:  # noqa: BLE001 - antes de send_message nada ha salido
            if conexion is not None:
                try:
                    conexion.close()
                except Exception:  # noqa: BLE001
                    pass
            raise EnvioNoRealizado(f"no se pudo conectar o autenticar ({type(e).__name__})") from None
        try:
            rechazados = conexion.send_message(msg, from_addr=self.remitente, to_addrs=[self.destino])
        except (smtplib.SMTPRecipientsRefused, smtplib.SMTPSenderRefused, smtplib.SMTPDataError) as e:
            # Respuesta negativa explícita del servidor: el mensaje no fue aceptado.
            raise EnvioNoRealizado(f"el servidor rechazó el mensaje ({type(e).__name__})") from None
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
    if not (estado["remitente_autorizado"] and estado["destino_autorizado"] and estado["destino_coincide_con_hook"]):
        return None
    try:
        puerto = int(proveedor.get("BOTOPS_MAIL_SMTP_PUERTO"))
    except (TypeError, ValueError):
        return None
    return TransporteSMTP(supervisor, proveedor.get("BOTOPS_MAIL_FROM"), proveedor.get("BOTOPS_MAIL_TO"),
                          proveedor.get("BOTOPS_MAIL_SMTP_HOST"), puerto, proveedor.get("BOTOPS_MAIL_USUARIO"),
                          proveedor.get("BOTOPS_MAIL_CLAVE"), smtp_ssl=smtp_ssl, interruptor=interruptor)
