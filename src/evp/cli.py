"""CLI `evp` (contracts/cli.md). Español para personas; `--json` devuelve un único sobre por stdout."""

from __future__ import annotations

import argparse
import importlib
import json
import sys
from collections.abc import Callable
from typing import Any

from evp.errores import ErrorEVP, ErrorInterno, ErrorValidacion

# Subcomandos que PUEDEN usar red (pasos de instalación explícitos, con --confirmo).
CON_RED = {"entorno construir-imagenes", "modelos descargar", "recursos descargar"}


class _Parser(argparse.ArgumentParser):
    def error(self, message: str) -> None:  # noqa: D401
        raise ErrorValidacion("USO_INVALIDO", f"Uso inválido: {message}")


def _handler(modulo: str, funcion: str) -> Callable[[argparse.Namespace], dict]:
    def _llamar(args: argparse.Namespace) -> dict:
        try:
            mod = importlib.import_module(modulo)
        except ModuleNotFoundError as e:
            raise ErrorInterno("NO_IMPLEMENTADO", f"Aún no implementado: {modulo}") from e
        f = getattr(mod, funcion, None)
        if f is None:
            raise ErrorInterno("NO_IMPLEMENTADO", f"Aún no implementado: {modulo}.{funcion}")
        return f(args)

    return _llamar


def construir_parser() -> argparse.ArgumentParser:
    comun = _Parser(add_help=False)
    comun.add_argument("--json", action="store_true", help="salida JSON (un único objeto)")

    p = _Parser(prog="evp", description="Editor de Videos Pro", parents=[comun])
    grupos = p.add_subparsers(dest="grupo", required=True, parser_class=_Parser)

    def sub(grupo_parser, nombre, handler, ayuda=""):
        sp = grupo_parser.add_parser(nombre, help=ayuda, parents=[comun])
        sp.set_defaults(_handler=handler)
        return sp

    def proyecto_arg(sp):
        sp.add_argument("-p", "--proyecto", required=True, help="<cliente>/<proyecto>")

    # entorno
    g = grupos.add_parser("entorno", parents=[comun]).add_subparsers(dest="cmd", required=True,
                                                                      parser_class=_Parser)
    sub(g, "verificar", _handler("evp.entorno", "cli_verificar"))
    sp = sub(g, "construir-imagenes", _handler("evp.entorno", "cli_construir_imagenes"))
    sp.add_argument("--confirmo", action="store_true")
    sp.add_argument("--solo", choices=["evp-media", "evp-alineador", "evp-motion", "evp-vision", "evp-voz", "evp-sonido"])

    # modelos
    g = grupos.add_parser("modelos", parents=[comun]).add_subparsers(dest="cmd", required=True,
                                                                      parser_class=_Parser)
    sp = sub(g, "descargar", _handler("evp.entorno", "cli_modelos_descargar"))
    sp.add_argument("--confirmo", action="store_true")
    sub(g, "verificar", _handler("evp.entorno", "cli_modelos_verificar"))

    # recursos gráficos (GSAP y fuentes OFL fijados en RECURSOS.lock)
    g = grupos.add_parser("recursos", parents=[comun]).add_subparsers(dest="cmd", required=True,
                                                                       parser_class=_Parser)
    sp = sub(g, "descargar", _handler("evp.entorno", "cli_recursos_descargar"))
    sp.add_argument("--confirmo", action="store_true")
    sub(g, "verificar", _handler("evp.entorno", "cli_recursos_verificar"))

    # cliente
    g = grupos.add_parser("cliente", parents=[comun]).add_subparsers(dest="cmd", required=True,
                                                                      parser_class=_Parser)
    sp = sub(g, "crear", _handler("evp.proyecto.clientes", "cli_crear"))
    sp.add_argument("--nombre", required=True)
    sp.add_argument("--nicho", required=True,
                    choices=["inmobiliario", "clinica_estetica", "clinica_medica", "cine_marca", "otro"])
    sp.add_argument("--carpeta", required=True, help="carpeta del cliente en Google Drive")
    sub(g, "listar", _handler("evp.proyecto.clientes", "cli_listar"))

    # perfil
    g = grupos.add_parser("perfil", parents=[comun]).add_subparsers(dest="cmd", required=True,
                                                                     parser_class=_Parser)
    sp = sub(g, "mostrar", _handler("evp.proyecto.perfil", "cli_mostrar"))
    sp.add_argument("-c", "--cliente", required=True)
    sp = sub(g, "guardar", _handler("evp.proyecto.perfil", "cli_guardar"))
    sp.add_argument("-c", "--cliente", required=True)
    sp.add_argument("--archivo", required=True)

    # proyecto
    g = grupos.add_parser("proyecto", parents=[comun]).add_subparsers(dest="cmd", required=True,
                                                                       parser_class=_Parser)
    sp = sub(g, "crear", _handler("evp.proyecto.proyecto", "cli_crear"))
    sp.add_argument("-c", "--cliente", required=True)
    sp.add_argument("--nombre", required=True)
    salud = sp.add_mutually_exclusive_group()
    salud.add_argument("--datos-salud", dest="datos_salud", action="store_true", default=None)
    salud.add_argument("--sin-datos-salud", dest="datos_salud", action="store_false")
    sp.add_argument("--consentimiento-id")
    sp.add_argument("--titular", help="seudónimo o código, nunca el nombre del paciente")
    sp.add_argument("--alcance")
    sp.add_argument("--vence", help="AAAA-MM-DD")
    for nombre, fn in [("estado", "cli_estado"), ("reabrir", "cli_reabrir")]:
        proyecto_arg(sub(g, nombre, _handler("evp.proyecto.proyecto", fn)))
    sp = sub(g, "cerrar", _handler("evp.proyecto.proyecto", "cli_cerrar"))
    proyecto_arg(sp)
    sp.add_argument("--borrar-derivados", action="store_true")
    sp.add_argument("--conservar-entregas", action="store_true")

    # ingesta
    g = grupos.add_parser("ingesta", parents=[comun]).add_subparsers(dest="cmd", required=True,
                                                                      parser_class=_Parser)
    sp = sub(g, "importar", _handler("evp.ingesta", "cli_importar"))
    proyecto_arg(sp)
    sp.add_argument("rutas", nargs="+")
    proyecto_arg(sub(g, "estado", _handler("evp.ingesta", "cli_estado")))

    # transcribir
    sp = grupos.add_parser("transcribir", parents=[comun])
    sp.set_defaults(_handler=_handler("evp.transcripcion", "cli_transcribir"))
    proyecto_arg(sp)
    que = sp.add_mutually_exclusive_group(required=True)
    que.add_argument("--medio")
    que.add_argument("--todos", action="store_true")
    sp.add_argument("--sin-alineador", action="store_true")

    # corrección de texto de la transcripción (subtítulos): los tiempos no cambian
    g = grupos.add_parser("transcripcion", parents=[comun]).add_subparsers(dest="cmd", required=True,
                                                                            parser_class=_Parser)
    sp = sub(g, "corregir", _handler("evp.transcripcion", "cli_corregir"))
    proyecto_arg(sp)
    sp.add_argument("--palabra", required=True, help="wNNNNNN")
    sp.add_argument("--texto", required=True, help="una sola palabra, con su puntuación")
    sp.add_argument("--origen", choices=["agente", "usuario"], default="agente",
                    help="quién corrige: el agente por defecto; «usuario» solo si el usuario lo dictó")

    # candidatos
    g = grupos.add_parser("candidatos", parents=[comun]).add_subparsers(dest="cmd", required=True,
                                                                         parser_class=_Parser)
    sp = sub(g, "listar", _handler("evp.transcripcion", "cli_candidatos_listar"))
    proyecto_arg(sp)
    sp.add_argument("--tipo", choices=["muletilla", "retoma", "falso_arranque", "silencio_largo",
                                       "sonido_no_transcrito"])
    sp.add_argument("--estado", choices=["pendiente", "convertido_en_corte", "descartado"])
    sp = sub(g, "descartar", _handler("evp.transcripcion", "cli_candidatos_descartar"))
    proyecto_arg(sp)
    sp.add_argument("--candidato", required=True)

    # línea de tiempo
    g = grupos.add_parser("lt", parents=[comun]).add_subparsers(dest="cmd", required=True,
                                                                 parser_class=_Parser)
    sp = sub(g, "crear", _handler("evp.linea_tiempo", "cli_crear"))
    proyecto_arg(sp)
    sp.add_argument("--medios", nargs="+", required=True)
    sp = sub(g, "mostrar", _handler("evp.linea_tiempo", "cli_mostrar"))
    proyecto_arg(sp)
    sp.add_argument("--resuelta", action="store_true")
    sp.add_argument("--version", type=int)
    for nombre, fn in [("deshacer", "cli_deshacer"), ("versiones", "cli_versiones"),
                       ("validar", "cli_validar")]:
        proyecto_arg(sub(g, nombre, _handler("evp.linea_tiempo", fn)))
    sp = sub(g, "volver", _handler("evp.linea_tiempo", "cli_volver"))
    proyecto_arg(sp)
    sp.add_argument("--version", type=int, required=True)
    corte = g.add_parser("corte", parents=[comun]).add_subparsers(dest="accion", required=True,
                                                                  parser_class=_Parser)
    sp = sub(corte, "proponer", _handler("evp.linea_tiempo", "cli_corte_proponer"))
    proyecto_arg(sp)
    sp.add_argument("--clip")
    sp.add_argument("--inicio", type=float)
    sp.add_argument("--fin", type=float)
    sp.add_argument("--categoria", choices=["silencio", "muletilla", "retoma", "falso_arranque",
                                            "contenido", "duracion", "otro"])
    sp.add_argument("--motivo")
    sp.add_argument("--desde-candidato")
    sp.add_argument("--confianza", type=float, default=1.0)
    sp.add_argument("--origen", choices=["agente", "usuario"], default="agente")
    for nombre, fn in [("aprobar", "cli_corte_aprobar"), ("rechazar", "cli_corte_rechazar")]:
        sp = sub(corte, nombre, _handler("evp.linea_tiempo", fn))
        proyecto_arg(sp)
        sp.add_argument("--corte", required=True)
        sp.add_argument("--origen", choices=["agente", "usuario"], default="agente")
    sp = sub(corte, "editar", _handler("evp.linea_tiempo", "cli_corte_editar"))
    proyecto_arg(sp)
    sp.add_argument("--corte", required=True)
    sp.add_argument("--inicio", type=float, required=True)
    sp.add_argument("--fin", type=float, required=True)
    sp.add_argument("--origen", choices=["usuario"], default="usuario")
    sp = sub(corte, "split", _handler("evp.edicion.ajustes", "cli_corte_split"))
    proyecto_arg(sp)
    sp.add_argument("--corte", required=True)
    sp.add_argument("--desfase-s", dest="desfase_s", type=float, required=True, help="<0 J, >0 L, 0 recto")
    sp.add_argument("--origen", choices=["agente", "usuario"], default="usuario")
    sp = sub(g, "ajustes", _handler("evp.edicion.ajustes", "cli_ajustes"))
    proyecto_arg(sp)
    sp.add_argument("--cadena-voz", dest="cadena_voz", choices=["ninguna", "natural", "limpieza"])
    sp.add_argument("--room-tone", dest="room_tone", choices=["si", "no"])
    sp.add_argument("--fundido-ms", dest="fundido_ms", type=float)
    sp.add_argument("--punch-in", dest="punch_in", choices=["si", "no"])
    sp.add_argument("--escala", type=float)
    sp.add_argument("--resolucion", help="ANCHOxALTO, p. ej. 1920x1080")

    # editar (fase 2): propuesta del primer corte
    g = grupos.add_parser("editar", parents=[comun]).add_subparsers(dest="cmd", required=True,
                                                                     parser_class=_Parser)
    sp = sub(g, "proponer", _handler("evp.edicion", "cli_proponer"))
    proyecto_arg(sp)
    sp.add_argument("--estilo", choices=["redes", "youtube", "premium"],
                    help="sin él: el estilo de las referencias de la marca (o youtube)")
    sp.add_argument("--sin-split", dest="sin_split", action="store_true")
    sp = sub(g, "mostrar", _handler("evp.edicion", "cli_mostrar"))
    proyecto_arg(sp)
    sp.add_argument("--propuesta")
    sp = sub(g, "aprobar", _handler("evp.edicion", "cli_aprobar"))
    proyecto_arg(sp)
    sp.add_argument("--propuesta", required=True)
    sp.add_argument("--todos", action="store_true")
    sp.add_argument("--excepto", help="cortes separados por coma")
    sp.add_argument("--rechazar-excepto", dest="rechazar_excepto", action="store_true")

    # revisión local (página estática, sin servidor)
    g = grupos.add_parser("revision", parents=[comun]).add_subparsers(dest="cmd", required=True,
                                                                       parser_class=_Parser)
    sp = sub(g, "crear", _handler("evp.edicion.revision", "cli_crear"))
    proyecto_arg(sp)
    sp.add_argument("--propuesta")
    sp.add_argument("--sin-render", dest="sin_render", action="store_true")
    sp = sub(g, "abrir", _handler("evp.edicion.revision", "cli_abrir"))
    proyecto_arg(sp)
    sp.add_argument("--propuesta")
    sp = sub(g, "aplicar", _handler("evp.edicion.revision", "cli_aplicar"))
    proyecto_arg(sp)
    sp.add_argument("--archivo", required=True)

    # licencias de música, stock y efectos (por cliente)
    g = grupos.add_parser("licencia", parents=[comun]).add_subparsers(dest="cmd", required=True,
                                                                       parser_class=_Parser)
    sp = sub(g, "registrar", _handler("evp.proyecto.licencias", "cli_registrar"))
    sp.add_argument("-c", "--cliente", required=True)
    sp.add_argument("--medio", required=True)
    sp.add_argument("--titulo", required=True)
    sp.add_argument("--tipo", choices=["musica", "stock_video", "efecto"], required=True)
    sp.add_argument("--licencia", required=True)
    sp.add_argument("--usos", required=True, help="redes,publicidad,youtube,tv")
    sp.add_argument("--prueba", required=True, help="ruta local o URL del comprobante (no se descarga)")
    sp.add_argument("--vence", help="AAAA-MM-DD")
    sp = sub(g, "listar", _handler("evp.proyecto.licencias", "cli_listar"))
    sp.add_argument("-c", "--cliente", required=True)

    # música
    g = grupos.add_parser("musica", parents=[comun]).add_subparsers(dest="cmd", required=True,
                                                                     parser_class=_Parser)
    sp = sub(g, "analizar", _handler("evp.edicion.musica", "cli_analizar"))
    proyecto_arg(sp)
    sp.add_argument("--medio", required=True)
    sp = sub(g, "poner", _handler("evp.edicion.musica", "cli_poner"))
    proyecto_arg(sp)
    sp.add_argument("--medio", required=True)
    sp.add_argument("--inicio-s", dest="inicio_s", type=float, default=0.0)
    sp.add_argument("--ducking-db", dest="ducking_db", type=float, default=14.0)
    sp.add_argument("--nivel-lu", dest="nivel_lu", type=float, default=-4.0)
    sp.add_argument("--final", choices=["natural", "fundido"], default="natural")
    sp.add_argument("--origen", choices=["agente", "usuario"], default="agente")
    sp = sub(g, "quitar", _handler("evp.edicion.musica", "cli_quitar"))
    proyecto_arg(sp)
    sp.add_argument("--origen", choices=["agente", "usuario"], default="agente")

    # B-roll
    g = grupos.add_parser("broll", parents=[comun]).add_subparsers(dest="cmd", required=True,
                                                                    parser_class=_Parser)
    sp = sub(g, "agregar", _handler("evp.edicion.broll", "cli_agregar"))
    proyecto_arg(sp)
    sp.add_argument("--medio", required=True)
    ancla = sp.add_mutually_exclusive_group(required=True)
    ancla.add_argument("--palabra")
    ancla.add_argument("--tiempo-origen", dest="tiempo_origen", type=float)
    sp.add_argument("--desplazamiento-s", dest="desplazamiento_s", type=float, default=0.0)
    sp.add_argument("--duracion-s", dest="duracion_s", type=float, required=True)
    sp.add_argument("--entrada-s", dest="entrada_s", type=float, default=0.0)
    sp.add_argument("--audio", choices=["ambiente", "silencio"], default="ambiente")
    sp.add_argument("--nivel-db", dest="nivel_db", type=float, default=-20.0)
    sp.add_argument("--sin-ajuste-tiempo", dest="sin_ajuste_tiempo", action="store_true")
    sp.add_argument("--origen", choices=["agente", "usuario"], default="agente")
    sp = sub(g, "quitar", _handler("evp.edicion.broll", "cli_quitar"))
    proyecto_arg(sp)
    sp.add_argument("--insercion", required=True)
    sp.add_argument("--origen", choices=["agente", "usuario"], default="agente")
    proyecto_arg(sub(g, "listar", _handler("evp.edicion.broll", "cli_listar")))

    # subtítulos, gráficos y motion (fase 3)
    sp = grupos.add_parser("subtitulos", parents=[comun])
    sp.set_defaults(_handler=_handler("evp.edicion.graficos", "cli_subtitulos"))
    proyecto_arg(sp)
    sp.add_argument("--desactivar", action="store_true")
    sp.add_argument("--estilo", choices=["frase", "palabra_clave", "palabra"],
                    help="palabra = 1 palabra por vez (máximo 2), como en reels")
    sp.add_argument("--max-caracteres", dest="max_caracteres", type=int)
    g = grupos.add_parser("grafico", parents=[comun]).add_subparsers(dest="cmd", required=True,
                                                                      parser_class=_Parser)
    sp = sub(g, "agregar", _handler("evp.edicion.graficos", "cli_agregar"))
    proyecto_arg(sp)
    sp.add_argument("--tipo", choices=["rotulo", "titulo", "cifra", "legal", "cierre", "golpe", "tarjeta"],
                    required=True, help="cierre = placa final · golpe = palabra enorme de énfasis ([chica] GRANDE) · "
                                        "tarjeta = interfaz flotante (con --plantilla)")
    sp.add_argument("--plantilla", choices=["lista", "factura", "contador", "chat", "calendario"],
                    help="tarjeta: lista/calendario [título, ítems…] · factura [título, concepto, sello, nota] · "
                         "contador [etiqueta, 1, 2…] · chat [contacto, mensaje, respuesta…]")
    sp.add_argument("--paso", action="append", help="palabra wNNNNNN en la que ocurre cada paso de la tarjeta")
    sp.add_argument("--texto", action="append", required=True, help="repetir por línea: nombre y cargo, etc.")
    sp.add_argument("--entrada", choices=["animada", "compuesta"], default="animada",
                    help="compuesta: ya formado en su primer cuadro (el gancho en 0 s, que es la miniatura)")
    ancla = sp.add_mutually_exclusive_group(required=True)
    ancla.add_argument("--palabra")
    ancla.add_argument("--tiempo-origen", dest="tiempo_origen", type=float)
    sp.add_argument("--desplazamiento-s", dest="desplazamiento_s", type=float, default=0.0)
    sp.add_argument("--duracion-s", dest="duracion_s", type=float)
    sp.add_argument("--motivo", required=True, help="por qué aparece este gráfico (regla Q33)")
    sp.add_argument("--fuente", help="de dónde sale el dato (obligatoria en cifras)")
    sp.add_argument("--detras-de-persona", dest="detras_de_persona", action="store_true",
                    help="el título queda detrás de la silueta de la persona")
    sp.add_argument("--origen", choices=["agente", "usuario"], default="agente")
    sp = sub(g, "quitar", _handler("evp.edicion.graficos", "cli_quitar"))
    proyecto_arg(sp)
    sp.add_argument("--grafico", required=True)
    sp.add_argument("--origen", choices=["agente", "usuario"], default="agente")
    proyecto_arg(sub(g, "listar", _handler("evp.edicion.graficos", "cli_listar")))
    proyecto_arg(sub(g, "revisar", _handler("evp.edicion.graficos", "cli_revisar")))
    sp = grupos.add_parser("motion", parents=[comun])
    sp.set_defaults(_handler=_handler("evp.edicion.graficos", "cli_motion"))
    proyecto_arg(sp)
    sp.add_argument("--personalidad", choices=["clinico_sereno", "lujo_editorial", "arquitectonico", "cine_epico",
                                               "social_premium"])
    sp.add_argument("--grano", type=float)
    sp.add_argument("--motion-blur", dest="motion_blur", choices=["si", "no"])
    sp.add_argument("--velo", choices=["si", "no"], help="velo de contraste automático (por defecto: si)")

    # checklist legal (fase 4)
    g = grupos.add_parser("legal", parents=[comun]).add_subparsers(dest="cmd", required=True, parser_class=_Parser)
    proyecto_arg(sub(g, "revisar", _handler("evp.qa.legal", "cli_revisar")))
    sp = sub(g, "confirmar", _handler("evp.qa.legal", "cli_confirmar"))
    proyecto_arg(sp)
    sp.add_argument("--item", required=True)
    sp.add_argument("--nota")
    sp.add_argument("--acepto-riesgo", dest="acepto_riesgo", action="store_true",
                    help="el usuario acepta un riesgo automático (la entrega queda PENDIENTE REVISIÓN LEGAL)")

    # privacidad: caras de terceros (fase 4)
    g = grupos.add_parser("privacidad", parents=[comun]).add_subparsers(dest="cmd", required=True,
                                                                         parser_class=_Parser)
    sp = sub(g, "detectar", _handler("evp.qa.privacidad", "cli_detectar"))
    proyecto_arg(sp)
    sp.add_argument("--medio")
    sp = sub(g, "difuminar", _handler("evp.qa.privacidad", "cli_difuminar"))
    proyecto_arg(sp)
    sp.add_argument("--pista", action="append", help="<medio>:<pista>, p. ej. 3fa9c1d2e8b7:t02")
    sp.add_argument("--todas-menos-principal", dest="todas_menos_principal", action="store_true")
    sp = sub(g, "consentir", _handler("evp.qa.privacidad", "cli_consentir"))
    proyecto_arg(sp)
    sp.add_argument("--pista", action="append", required=True)

    # revisor independiente (fase 4)
    g = grupos.add_parser("revisor", parents=[comun]).add_subparsers(dest="cmd", required=True, parser_class=_Parser)
    sp = sub(g, "paquete", _handler("evp.qa.revisor", "cli_paquete"))
    proyecto_arg(sp)
    sp.add_argument("--render", required=True)
    sp = sub(g, "registrar", _handler("evp.qa.revisor", "cli_registrar"))
    proyecto_arg(sp)
    sp.add_argument("--render", required=True)
    sp.add_argument("--archivo", required=True)

    # crear desde cero (fase 7): voz local en español latino y explicativos sobre un lienzo de marca
    def guion_args(sp):
        proyecto_arg(sp)
        fuente = sp.add_mutually_exclusive_group(required=True)
        fuente.add_argument("--guion", help="archivo .txt con el guion (UTF-8)")
        fuente.add_argument("--texto", help="guion corto en la línea de comandos")
        sp.add_argument("--estilo", choices=["sereno", "natural", "energico"], default="natural")
        sp.add_argument("--semilla", type=int, help="misma semilla + mismo guion → mismo audio")

    g = grupos.add_parser("voz", parents=[comun]).add_subparsers(dest="cmd", required=True, parser_class=_Parser)
    guion_args(sub(g, "generar", _handler("evp.voz.explicativo", "cli_voz_generar")))
    g = grupos.add_parser("crear", parents=[comun]).add_subparsers(dest="cmd", required=True, parser_class=_Parser)
    sp = sub(g, "explicativo", _handler("evp.voz.explicativo", "cli_crear_explicativo"))
    guion_args(sp)
    sp.add_argument("--formato", choices=["16:9", "9:16", "4:5", "1:1"])
    sp.add_argument("--duracion-s", dest="duracion_s", type=float,
                    help="duración total del video; lo que sobra tras la voz queda para el cierre de marca")

    # plantillas por nicho y reencuadre (fase 6)
    g = grupos.add_parser("plantilla", parents=[comun]).add_subparsers(dest="cmd", required=True,
                                                                        parser_class=_Parser)
    sp = sub(g, "listar", _handler("evp.plantillas.aplicar", "cli_listar"))
    sp.add_argument("--nicho", choices=["inmobiliario", "clinica_estetica", "clinica_medica", "cine_marca", "otro"])
    sp = sub(g, "mostrar", _handler("evp.plantillas.aplicar", "cli_mostrar"))
    sp.add_argument("--id", required=True)
    sp = sub(g, "aplicar", _handler("evp.plantillas.aplicar", "cli_aplicar"))
    proyecto_arg(sp)
    sp.add_argument("--id", required=True)
    sp.add_argument("--reemplazar", action="store_true", help="pisa también lo que el usuario ya confirmó")
    sp = grupos.add_parser("reencuadre", parents=[comun])
    sp.set_defaults(_handler=_handler("evp.edicion.ajustes", "cli_reencuadre"))
    proyecto_arg(sp)
    sp.add_argument("--activo", choices=["si", "no"])
    sp.add_argument("--pista", help="tNN de la detección de caras (por defecto: la persona titular)")
    sp.add_argument("--zona-muerta", dest="zona_muerta", type=float)
    sp.add_argument("--velocidad-max", dest="velocidad_max", type=float)

    # dirección (fase 5): brief, storyboard, puertas, referencias y lecciones
    g = grupos.add_parser("brief", parents=[comun]).add_subparsers(dest="cmd", required=True, parser_class=_Parser)
    sp = sub(g, "guardar", _handler("evp.direccion.brief", "cli_guardar"))
    proyecto_arg(sp)
    sp.add_argument("--archivo", required=True)
    proyecto_arg(sub(g, "mostrar", _handler("evp.direccion.brief", "cli_mostrar")))
    sp = sub(g, "confirmar", _handler("evp.direccion.brief", "cli_confirmar"))
    proyecto_arg(sp)
    sp.add_argument("--campo", action="append", required=True, help="solo si el usuario lo confirmó")

    g = grupos.add_parser("storyboard", parents=[comun]).add_subparsers(dest="cmd", required=True,
                                                                         parser_class=_Parser)
    proyecto_arg(sub(g, "esqueleto", _handler("evp.direccion.storyboard", "cli_esqueleto")))
    sp = sub(g, "guardar", _handler("evp.direccion.storyboard", "cli_guardar"))
    proyecto_arg(sp)
    sp.add_argument("--archivo", required=True)
    proyecto_arg(sub(g, "mostrar", _handler("evp.direccion.storyboard", "cli_mostrar")))
    sp = sub(g, "pagina", _handler("evp.direccion.storyboard", "cli_pagina"))
    proyecto_arg(sp)
    sp.add_argument("--abrir", action="store_true")

    g = grupos.add_parser("puerta", parents=[comun]).add_subparsers(dest="cmd", required=True, parser_class=_Parser)
    sp = sub(g, "estado", _handler("evp.direccion.puertas", "cli_estado"))
    proyecto_arg(sp)
    sp.add_argument("--render")
    sp = sub(g, "aprobar", _handler("evp.direccion.puertas", "cli_aprobar"))
    proyecto_arg(sp)
    sp.add_argument("--puerta", required=True, choices=["brief", "storyboard", "primer_corte", "master"])
    sp.add_argument("--render")
    sp.add_argument("--nota", required=True, help="lo que dijo el usuario al aprobar")

    g = grupos.add_parser("referencias", parents=[comun]).add_subparsers(dest="cmd", required=True,
                                                                          parser_class=_Parser)
    sp = sub(g, "analizar", _handler("evp.direccion.referencias", "cli_analizar"))
    sp.add_argument("-c", "--cliente", required=True)
    sp.add_argument("--archivo", action="append")
    sp = sub(g, "mostrar", _handler("evp.direccion.referencias", "cli_mostrar"))
    sp.add_argument("-c", "--cliente", required=True)

    g = grupos.add_parser("leccion", parents=[comun]).add_subparsers(dest="cmd", required=True, parser_class=_Parser)
    sp = sub(g, "registrar", _handler("evp.direccion.lecciones", "cli_registrar"))
    sp.add_argument("-c", "--cliente")
    sp.add_argument("--global", dest="global_", action="store_true")
    sp.add_argument("--sintoma", required=True)
    sp.add_argument("--causa", required=True)
    sp.add_argument("--solucion", required=True)
    sp.add_argument("--ambito", choices=["edicion", "motion", "audio", "legal", "entrega", "general"],
                    default="general")
    sp = sub(g, "listar", _handler("evp.direccion.lecciones", "cli_listar"))
    sp.add_argument("-c", "--cliente")
    sp.add_argument("-p", "--proyecto")
    sp.add_argument("--ambito", choices=["edicion", "motion", "audio", "legal", "entrega", "general"])

    # caché de análisis (por proyecto)
    g = grupos.add_parser("cache", parents=[comun]).add_subparsers(dest="cmd", required=True,
                                                                    parser_class=_Parser)
    proyecto_arg(sub(g, "limpiar", _handler("evp.proyecto.cache", "cli_limpiar")))

    # render / verificar / entregar
    sp = grupos.add_parser("render", parents=[comun])
    sp.set_defaults(_handler=_handler("evp.render.ejecutar", "cli_render"))
    proyecto_arg(sp)
    sp.add_argument("--modo", choices=["previsualizacion", "master"], required=True)
    sp.add_argument("--version", type=int)
    sp.add_argument("--destino", default="redes")
    sp = grupos.add_parser("verificar", parents=[comun])
    sp.set_defaults(_handler=_handler("evp.verificacion.informe", "cli_verificar"))
    proyecto_arg(sp)
    sp.add_argument("--render", required=True)
    sp = grupos.add_parser("entregar", parents=[comun])
    sp.set_defaults(_handler=_handler("evp.verificacion.informe", "cli_entregar"))
    proyecto_arg(sp)
    sp.add_argument("--render", required=True)
    sp.add_argument("--plataformas", help="versiones ya exportadas que también se entregan (p. ej. reels,whatsapp)")
    sp.add_argument("--confirmo", action="store_true")

    # entrega multiplataforma y exportación a editores (fase 8)
    g = grupos.add_parser("exportar", parents=[comun]).add_subparsers(dest="cmd", required=True, parser_class=_Parser)
    sp = sub(g, "plataformas", _handler("evp.entrega.plataformas", "cli_plataformas"))
    proyecto_arg(sp)
    sp.add_argument("--render", required=True)
    sp.add_argument("--plataformas", required=True, help="reels,tiktok,shorts,youtube,whatsapp")
    sp = sub(g, "nle", _handler("evp.entrega.nle", "cli_nle"))
    proyecto_arg(sp)
    sp.add_argument("--render", required=True)
    sp.add_argument("--formatos", help="otio,fcpxml,edl (por defecto: los tres)")
    return p


def _nombre_comando(args: argparse.Namespace) -> str:
    partes = [getattr(args, "grupo", None), getattr(args, "cmd", None), getattr(args, "accion", None)]
    return " ".join(x for x in partes if x)


def _imprimir_humano(comando: str, sobre: dict[str, Any]) -> None:
    if sobre["ok"]:
        datos = sobre["datos"]
        resumen = datos.get("resumen_es") if isinstance(datos, dict) else None
        print(resumen or f"✅ {comando}: listo.")
        for a in sobre["advertencias"]:
            print(f"⚠️  {a.get('mensaje_es', a)}")
    else:
        for e in sobre["errores"]:
            print(f"⛔ {e['mensaje_es']} [{e['codigo']}]", file=sys.stderr)


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    quiere_json = "--json" in argv
    comando = "?"
    sobre: dict[str, Any] = {"ok": False, "comando": comando, "datos": {}, "advertencias": [],
                             "errores": []}
    salida = 0
    try:
        args = construir_parser().parse_args(argv)
        comando = _nombre_comando(args)
        sobre["comando"] = comando
        if comando not in CON_RED:
            from evp.seguridad import guardia_red

            guardia_red.activar()
        resultado = args._handler(args) or {}
        sobre["advertencias"] = resultado.pop("_advertencias", [])
        sobre["datos"] = resultado
        sobre["ok"] = True
    except ErrorEVP as e:
        sobre["errores"] = [e.como_dict()]
        salida = e.salida
    except KeyboardInterrupt:
        sobre["errores"] = [{"codigo": "INTERRUMPIDO", "mensaje_es": "Operación interrumpida.",
                             "detalle": {}}]
        salida = 10
    except Exception as e:  # noqa: BLE001 — la CLI nunca muestra trazas al usuario
        sobre["errores"] = [{"codigo": "ERROR_INTERNO",
                             "mensaje_es": f"Error interno inesperado ({type(e).__name__}).",
                             "detalle": {}}]
        salida = 10
    if quiere_json:
        print(json.dumps(sobre, ensure_ascii=False, default=str))
    else:
        _imprimir_humano(comando, sobre)
    return salida
