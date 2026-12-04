# Cómo instalar el Editor de Videos Pro (Vivante)

Es un agente que **edita los reels de Vivante con su estilo aprobado**: cámara que compone, letra grande, motion graphics hechos con código y sonido de teclado.
Corre dentro de **Claude Code**. Todo el video y el audio se procesan en un contenedor **sin internet**.

Tiempo: unos 40–60 minutos la primera vez (la mayor parte es la compilación automática del paso 4).

## 1 · Lo que se instala una sola vez

### Windows 10 u 11
1. **WSL2 con Ubuntu:** abre PowerShell como administrador y escribe `wsl --install -d Ubuntu`. Reinicia y crea tu usuario de Ubuntu.
2. **Docker Desktop:** instálalo desde docker.com. En *Settings → Resources → WSL integration*, activa **Ubuntu**.
3. **Dentro de Ubuntu** (desde el menú Inicio, «Ubuntu»):
   `sudo apt update && sudo apt install -y git curl unzip`
4. **uv:** `curl -LsSf https://astral.sh/uv/install.sh | sh` (después cierra y vuelve a abrir Ubuntu).
5. **Claude Code dentro de Ubuntu:** sigue la guía oficial de Claude Code para Linux/WSL.

> Todo lo demás se hace DENTRO de Ubuntu (WSL), no en PowerShell.

### Mac Intel
1. **Docker Desktop** desde docker.com, abierto y encendido.
2. En Terminal: `xcode-select --install` (trae git).
3. **uv:** `curl -LsSf https://astral.sh/uv/install.sh | sh`.
4. **Claude Code:** sigue la guía oficial.

### Mac con chip Apple (M1, M2, M3…)
Igual que en Mac Intel. Puedes usar Docker Desktop o apple/container.

## 2 · Bajar el agente
Necesitas acceso al repo privado: el dueño te invita a tu usuario de GitHub.

```bash
git clone https://github.com/<dueño>/<repo>.git ~/EditorVideosPro
cd ~/EditorVideosPro
```

**Tiene que quedar exactamente en `~/EditorVideosPro`.**

## 3 · Instalar
```bash
./instalar.sh
```

Revisa que no falte nada. Después:
- instala Python con las versiones exactas;
- baja las letras, los modelos y los recursos, cada uno verificado con su huella;
- arma los contenedores;
- corre las pruebas.

Si algo falta, te dice qué instalar y cómo.

- **Letras:** por defecto usa **Inter Display**, libre y muy parecida a SF Pro. Si tienes un Mac con SF Pro instalada (se baja de developer.apple.com/fonts bajo la licencia de Apple), usa `LETRAS_SF=1 ./instalar.sh` para que use esa.
- **Imágenes con IA (opcional):** el agente usa Higgsfield para imágenes. Necesitas tu propia cuenta y tu propia clave; las claves NUNCA vienen en el repo.

## 4 · Usarlo
1. Copia el video en bruto a `~/EditorVideosPro/MATERIAL/3_CRUDOS/`. Pon tus logos en `MATERIAL/4_LOGOS/`.
2. Abre Claude Code en esa carpeta:
   ```bash
   cd ~/EditorVideosPro && claude
   ```
3. Escribe: **«vamos a editar un video de Vivante»** y dile cuál es el crudo.
4. El agente propone el plan, muestra cuadros de prueba y entrega el video en `MATERIAL/1_VIDEOS_ENTREGADOS/`.

## 5 · Actualizar
Cuando el dueño publique mejoras:
```bash
cd ~/EditorVideosPro && git pull && ./instalar.sh
```

## Notas importantes (Windows y Mac Intel con Docker)
- **Docker Desktop:**
  - en *Settings → General*, apaga **«Send usage statistics»**: el agente no manda nada a internet y Docker tampoco debería;
  - en *Resources*, dale **8 GB de memoria o más**;
  - es gratis para empresas de menos de 250 empleados y menos de US$10 millones de ingresos.
- **Usuario de Ubuntu:** `id -u` debe dar `1000`, que es el normal si es el primer usuario de WSL. Si no, el contenedor no puede escribir los resultados.
- **El repo vive dentro de Ubuntu** (`~/EditorVideosPro`), nunca en `C:\` ni en `/mnt/c/`: allí Docker es lento y falla con los permisos.
- **En Windows y Mac Intel están las 4 piezas que usa la edición de reels:** video y audio, motion graphics, cara y silueta, y sonido. La **voz sintética** (`evp-voz`) y el **alineador** (`evp-alineador`) todavía solo arman en Mac con chip Apple. Los reels de Vivante no los necesitan; el instalador los omite y avisa.
- Más detalle técnico del motor Docker: `docs/INSTALAR_docker.md` y `docs/adr/0015-*`.

## Si algo falla
| Problema | Qué hacer |
|---|---|
| `falta un motor de contenedores` | Abre Docker Desktop y espera a que diga *Engine running*. En Windows, revisa la integración WSL |
| Falla `construir-imagenes` por una huella (hash) de Python | Las dependencias de una imagen se fijaron en un Mac con chip Apple; en Intel/Windows hay que volver a fijarlas. Pídele a Claude Code: «re-fija las dependencias de la imagen que falló» (ver `docs/adr/0015-*`) |
| `la huella no coincide con deps/LETRAS.lock` | El archivo de letra cambió en su origen. No lo instales; avisa al dueño |
| Docker va muy lento en Windows | Deja el repo dentro de Ubuntu (`~/EditorVideosPro`), nunca en `/mnt/c/...` |
