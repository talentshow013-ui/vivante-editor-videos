"""SISTEMA DE FILTROS (skill efectos-color, 29-nov). Saca un filtro (.cube) de lo que Juan tenga y lo aplica. El video y las imágenes se decodifican SOLO en evp-media (sin red);
aquí llegan muestras RGB crudas (números) y se escribe texto .cube.

  copiar  <ref.mp4|png> <nuestro.mp4|png> <nombre> [--fuerza 0.85]   → copia el LOOK de una referencia (color de Reinhard en Lab + curva de luz por histograma)
  par     <sin_filtro.png> <con_filtro.png> <nombre>                  → saca el filtro EXACTO de un par antes/después (p. ej. el mismo cuadro exportado de CapCut sin y con filtro)
  probar  <lut.cube> <video|png> [t1,t2,…]                            → hoja antes | después para revisar

Los .cube salen en ~/EditorVideosPro/herramientas/color/luts/ (LUT_3D_SIZE 33: lo leen CapCut, Premiere, DaVinci y ffmpeg lut3d)."""
import sys
from pathlib import Path
import numpy as np
from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto
LUTS = Path(__file__).resolve().parent / "luts"; LUTS.mkdir(exist_ok=True); TMP = Path.home() / "EditorVideosPro/cache/color_tmp"; TMP.mkdir(parents=True, exist_ok=True)
S = 192   # lado de las muestras crudas

def muestras(ruta: Path, n: int = 16, tag: str = "a") -> np.ndarray:
    """n cuadros repartidos (o la imagen) → RGB crudo S×S por cuadro, decodificado en el contenedor."""
    ruta = ruta.resolve(); out = TMP / f"{tag}.rgb"
    es_img = ruta.suffix.lower() in (".png", ".jpg", ".jpeg", ".heic", ".tif", ".tiff", ".webp")
    vf = f"scale={S}:{S}:flags=area,format=rgb24"
    if es_img: sh = f'ffmpeg -nostdin -v error -y -i "/m/{ruta.name}" -frames:v 1 /tmp/a.png && ffmpeg -nostdin -v error -y -i /tmp/a.png -vf "{vf}" -f rawvideo /salida/{tag}.rgb'
    else: sh = (f'd=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "/m/{ruta.name}"); '
                f'ffmpeg -nostdin -v error -y -i "/m/{ruta.name}" -vf "fps={n}/$d,{vf}" -frames:v {n} -f rawvideo /salida/{tag}.rgb')
    r = por_defecto().ejecutar(config.IMAGEN_MEDIA, ["sh", "-c", sh], montajes=[Montaje(ruta.parent, "/m")], salida_rw=TMP, timeout_s=900)
    assert r.codigo == 0, r.errores[-400:]
    a = np.frombuffer(out.read_bytes(), np.uint8).reshape(-1, 3).astype(np.float64) / 255; out.unlink(); return a

# --- espacio Lab (sRGB D65) ---
def _lin(c): return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
def _gam(c): c = np.clip(c, 0, 1); return np.where(c <= 0.0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - 0.055)
M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]]); W = np.array([0.95047, 1.0, 1.08883])
def rgb2lab(rgb):
    xyz = _lin(rgb) @ M.T / W; f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[:, 1] - 16, 500 * (f[:, 0] - f[:, 1]), 200 * (f[:, 1] - f[:, 2])], 1)
def lab2rgb(lab):
    fy = (lab[:, 0] + 16) / 116; fx = fy + lab[:, 1] / 500; fz = fy - lab[:, 2] / 200; f = np.stack([fx, fy, fz], 1)
    xyz = np.where(f > 0.206893, f ** 3, (f - 16 / 116) / 7.787) * W; return _gam(xyz @ np.linalg.inv(M).T)

def rejilla(n=33):
    v = np.linspace(0, 1, n); b, g, r = np.meshgrid(v, v, v, indexing="ij"); return np.stack([r.ravel(), g.ravel(), b.ravel()], 1)   # R cambia más rápido (orden .cube)

def escribe_cube(rgb, nombre, n=33, titulo=""):
    p = LUTS / f"{nombre}.cube"; lin = [f'TITLE "{titulo or nombre}"', f"LUT_3D_SIZE {n}", "DOMAIN_MIN 0 0 0", "DOMAIN_MAX 1 1 1"]
    lin += [f"{a:.5f} {b:.5f} {c:.5f}" for a, b, c in np.clip(rgb, 0, 1)]; p.write_text("\n".join(lin) + "\n"); return p

def copiar(ref, nuestro, nombre, fuerza=0.85):
    A = rgb2lab(muestras(Path(ref), tag="ref")); B = rgb2lab(muestras(Path(nuestro), tag="nos"))
    G = rejilla(); L = rgb2lab(G)
    qs = np.linspace(0, 100, 101); qa, qb = np.percentile(A[:, 0], qs), np.percentile(B[:, 0], qs)        # luz: curva por percentiles (contraste, negros, altas)
    Lp = np.interp(L[:, 0], qb, qa)
    ab = (L[:, 1:] - B[:, 1:].mean(0)) * (A[:, 1:].std(0) / (B[:, 1:].std(0) + 1e-6)) + A[:, 1:].mean(0)   # color: Reinhard (tono y saturación de la ref)
    out = lab2rgb(np.column_stack([Lp, ab])); out = G + fuerza * (out - G)
    p = escribe_cube(out, nombre, titulo=f"{nombre} (copia de {Path(ref).name})")
    print(f"✓ {p}\n  ref: L {np.percentile(A[:,0],[5,50,95]).round(1)} · croma {np.hypot(A[:,1],A[:,2]).mean():.1f} · a/b {A[:,1].mean():+.1f}/{A[:,2].mean():+.1f}")
    print(f"  nuestro: L {np.percentile(B[:,0],[5,50,95]).round(1)} · croma {np.hypot(B[:,1],B[:,2]).mean():.1f} · a/b {B[:,1].mean():+.1f}/{B[:,2].mean():+.1f}")

def par(sin, con, nombre, n=33):
    a, b = muestras(Path(sin), tag="sin"), muestras(Path(con), tag="con"); assert len(a) == len(b), "las dos imágenes deben ser el MISMO cuadro"
    idx = np.clip(np.rint(a * (n - 1)).astype(int), 0, n - 1); k = idx[:, 0] + n * idx[:, 1] + n * n * idx[:, 2]
    suma = np.zeros((n ** 3, 3)); cnt = np.zeros(n ** 3); np.add.at(suma, k, b - a); np.add.at(cnt, k, 1)   # desplazamiento medio por celda
    d = np.where(cnt[:, None] > 0, suma / np.maximum(cnt, 1)[:, None], 0).reshape(n, n, n, 3); w = (cnt > 0).astype(float).reshape(n, n, n)
    for _ in range(60):   # rellena las celdas sin muestras difundiendo desde las vecinas (colores que el cuadro no tenía)
        dn = sum(np.roll(d * w[..., None], s, ax) for ax in range(3) for s in (1, -1)); wn = sum(np.roll(w, s, ax) for ax in range(3) for s in (1, -1))
        vacio = w == 0; d[vacio] = (dn[vacio] / np.maximum(wn[vacio], 1e-9)[:, None]); w = np.where(vacio & (wn > 0), 0.5, w)
    G = rejilla(n); out = G + d.reshape(-1, 3); print("✓", escribe_cube(out, nombre, n, f"{nombre} (sacado de un par antes/después)"), f"· celdas con muestra {int((cnt > 0).sum())}/{n**3}")

def probar(lut, video, tiempos="1,3,5"):
    lut, video = Path(lut).resolve(), Path(video).resolve(); ts = [float(x) for x in tiempos.split(",")]
    cmd = [f'ffmpeg -nostdin -v error -y -ss {t} -i "/m/{video.name}" -frames:v 1 -filter_complex "[0]scale=360:-2,split[a][b];[b]lut3d=file=/l/{lut.name}[c];[a][c]hstack" /salida/p{i}.png' for i, t in enumerate(ts)]
    cmd.append(f'ffmpeg -nostdin -v error -y {" ".join(f"-i /salida/p{i}.png" for i in range(len(ts)))} -filter_complex "vstack=inputs={len(ts)}" /salida/prueba_{lut.stem}.jpg' if len(ts) > 1 else f"cp /salida/p0.png /salida/prueba_{lut.stem}.png")
    r = por_defecto().ejecutar(config.IMAGEN_MEDIA, ["sh", "-c", " && ".join(cmd)], montajes=[Montaje(video.parent, "/m"), Montaje(lut.parent, "/l")], salida_rw=TMP, timeout_s=600)
    assert r.codigo == 0, r.errores[-400:]; print("hoja antes | después:", TMP / f"prueba_{lut.stem}.jpg")

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(0)
    if a[0] == "copiar": copiar(a[1], a[2], a[3], float(a[a.index("--fuerza") + 1]) if "--fuerza" in a else 0.85)
    elif a[0] == "par": par(a[1], a[2], a[3])
    elif a[0] == "probar": probar(a[1], a[2], a[3] if len(a) > 3 else "1,3,5")
