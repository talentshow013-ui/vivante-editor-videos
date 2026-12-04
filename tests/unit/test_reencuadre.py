"""Camarógrafo virtual (US2): quieto en la zona muerta, movimientos suaves y acotados, expresión fiel."""

import ast
import math
import operator

import pytest

from evp.render import reencuadre as rc

W, H = 1920, 1080
CW = 608   # 9:16 desde 1080 de alto


def test_recorte_por_aspecto():
    assert rc.recorte(1920, 1080, 1080, 1920) == (608, 1080)
    assert rc.recorte(1920, 1080, 1080, 1350) == (864, 1080)     # 4:5
    assert rc.recorte(1920, 1080, 1920, 1080) is None             # mismo aspecto: nada
    assert rc.recorte(1080, 1920, 1080, 1920) is None             # vertical → vertical


def test_persona_quieta_la_camara_no_se_mueve():
    muestras = [(i / 4, 700 + 8 * math.sin(i)) for i in range(40)]   # temblor de la detección, ±8 px
    claves = rc.camarografo(muestras, W, CW)
    assert rc.movimiento_total(claves, 0, 10) == 0                    # SC-602
    assert abs(rc.x_en(claves, 5) + CW / 2 - 700) < 10


def test_persona_que_camina_la_sigue_con_error_bajo_y_sin_saltos():
    # quieta 2 s a la izquierda, camina 4 s hasta la derecha, quieta 3 s
    def centro(t):
        return 400 if t < 2 else (400 + (1500 - 400) * (t - 2) / 4 if t < 6 else 1500)
    muestras = [(i / 4, centro(i / 4)) for i in range(36)]
    claves = rc.camarografo(muestras, W, CW)
    errores = [abs(rc.x_en(claves, t / 30) + CW / 2 - min(max(centro(t / 30), CW / 2), W - CW / 2)) for t in range(270)]
    assert sum(errores) / len(errores) < 0.08 * CW                    # SC-601
    paso = [abs(rc.x_en(claves, (i + 1) / 30) - rc.x_en(claves, i / 30)) for i in range(269)]
    assert max(paso) <= 0.6 * CW / 30 * 1.6                           # sin saltos: ≤ velocidad máx. con smoothstep
    assert rc.movimiento_total(claves, 7, 9) == 0                     # al llegar se queda quieta


def test_nunca_se_sale_del_cuadro():
    muestras = [(0, 5.0), (1, 5.0), (2, 1915.0), (3, 1915.0)]
    claves = rc.camarografo(muestras, W, CW)
    assert all(0 <= x <= W - CW for _, x, _ in claves)


@pytest.mark.parametrize("t", [0.0, 1.9, 2.3, 3.7, 5.0, 8.8, 30.0])
def test_la_expresion_de_ffmpeg_es_el_mismo_recorrido(t):
    muestras = [(i / 4, 400 if i < 8 else 1500) for i in range(40)]
    claves = rc.camarografo(muestras, W, CW)
    expr = rc.expresion(claves, 0, 30)
    assert _evaluar(expr, t) == pytest.approx(rc.x_en(claves, t), abs=0.05)


_OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}
_FUNC = {"si": lambda c, a, b: a if c else b, "lt": lambda a, b: a < b, "pow": pow}


def _evaluar(expr: str, t: float) -> float:
    """Evaluador mínimo (sin eval) de la expresión de FFmpeg: números, t, + − × ÷ e if/lt/pow."""
    def nodo(n):
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
            return n.value
        if isinstance(n, ast.Name) and n.id == "t":
            return t
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub):
            return -nodo(n.operand)
        if isinstance(n, ast.BinOp) and type(n.op) in _OPS:
            return _OPS[type(n.op)](nodo(n.left), nodo(n.right))
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in _FUNC:
            args = [nodo(a) for a in n.args]
            return _FUNC[n.func.id](*args)
        raise ValueError(f"nodo no permitido: {ast.dump(n)}")
    return nodo(ast.parse(expr.replace("if(", "si("), mode="eval").body)   # «if» es palabra reservada en Python


def test_expresion_de_una_pieza_solo_lleva_sus_keyframes():
    muestras = [(i / 4, 400 if i < 8 else (1500 if i < 200 else 700)) for i in range(400)]
    claves = rc.camarografo(muestras, W, CW)
    corta = rc.expresion(claves, 10, 20)
    assert rc.expresion(claves, 0, 100).count("if(") > corta.count("if(")
    assert corta.count("if(") <= 4
