# Instalar en Windows (WSL2) o Mac Intel: motor Docker

En estos equipos no existe apple/container, así que `evp` usa **Docker** con las mismas garantías: sin red, solo lectura, usuario sin privilegios e imágenes fijadas por digest (ADR-0015). Elige el motor solo. Para forzarlo: `export EVP_MOTOR=docker`.

## Windows 10 22H2 o Windows 11

1. **Instala WSL2 con Ubuntu.** En PowerShell como administrador corre `wsl --install -d Ubuntu-24.04` y reinicia. Al abrir Ubuntu, crea tu usuario: ese será el uid 1000.
2. **Instala Docker Desktop** (docker.com) y en *Settings* deja así:
   - *General* → «Use the WSL 2 based engine» ✅
   - *General* → «Send usage statistics» ❌ (sin telemetría). No inicies sesión ni actives Docker AI o extensiones.
   - *Resources* → *WSL integration* → activa **Ubuntu-24.04**.
   - Memoria: WSL2 usa por defecto la mitad de la RAM. Con 16 GB o más, crea `C:\Users\<tú>\.wslconfig` con:

     ```
     [wsl2]
     memory=12GB
     ```

     Luego corre `wsl --shutdown`.
   - Alternativa sin Docker Desktop (open source y sin telemetría): instala Docker Engine (`docker-ce`) **dentro** de Ubuntu, siguiendo la guía oficial para Ubuntu.
3. **Comprueba, dentro de Ubuntu** (todo `evp` se corre ahí, nunca desde PowerShell):

   ```bash
   id -u                                                    # debe decir 1000
   docker info --format '{{.OSType}} {{.Architecture}}'     # linux x86_64
   docker context ls                                         # el de la * debe ser unix:///…
   ```

4. **Deja el paquete dentro de WSL**, en `~/EditorVideosPro/paquete/editor-videos-pro`. En `/mnt/c/…` es lento. Instala `uv` (docs.astral.sh/uv).

## Mac Intel

1. Instala **Docker Desktop para Mac con chip Intel**. Colima también sirve.
2. En *Settings*:
   - «Send usage statistics» ❌
   - *Resources*: memoria de 10 GB o más y las CPU que puedas.
   - *File sharing*: debe incluir `/Users` (viene por defecto).
3. Comprueba: `docker info --format '{{.OSType}} {{.Architecture}}'` debe decir `linux x86_64`.

## Construir las imágenes (una vez, con internet)

```bash
cd ~/EditorVideosPro/paquete/editor-videos-pro
uv sync --frozen
uv run evp entorno construir-imagenes --confirmo
uv run evp modelos descargar --confirmo       # si aún no están
uv run evp recursos descargar --confirmo      # si aún no están
```

En x86_64 hoy se construyen **evp-media, evp-motion y evp-sonido**. **evp-alineador, evp-vision y evp-voz salen como «omitidas»**: sus hashes están fijados para arm64 y hay que re-fijarlos antes (ADR-0015, riesgo 1).

## Prueba de humo

```bash
# 1) Motor elegido y FFmpeg aislado
uv run python -c "from evp.seguridad.contenedor import por_defecto as p; c=p(); print(c.NOMBRE, c.servicio_activo()); r=c.ejecutar('evp-media', ['ffprobe','-version'], montajes=[]); print(r.codigo, r.texto.splitlines()[0])"
#    Esperado: «Docker True» y «0 ffprobe version 9.0.2 …»

# 2) Chequeo completo del entorno
uv run evp entorno verificar
#    Deben pasar: container_activo («Docker … en ejecución»), contenedor_sin_red, guardia_red y
#    filevault (en Windows mira BitLocker de C:).
#    imagenes_digest fallará en x86_64 mientras falten las 3 imágenes omitidas.
```

Si algo dice «no es local», revisa `DOCKER_HOST` y `docker context ls`: solo se acepta un socket `unix://` de este equipo.
