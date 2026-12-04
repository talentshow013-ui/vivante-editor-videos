# ADR-0015 — Motor Docker para Windows (WSL2) y Mac Intel, con las mismas garantías que apple/container

- **Estado**: Aceptado (4-dic-2026, aprobado por el dueño del proyecto). Docker Desktop es software propietario y tiene telemetría (ver ADR-0003), así que entra como excepción con dos condiciones: «Send usage statistics» apagado en *Settings → General* (lo pide `INSTALAR.md`) y uso solo dentro de la licencia gratuita (empresa de menos de 250 empleados y US$10M). Alternativa sin telemetría: Docker Engine dentro de WSL.
- **Fecha**: 2026-12-04
- **Relacionadas**: ADR-0003 (apple/container como sandbox), ADR-0004 (FFmpeg como proceso aparte) y ADR-0005 (renderizador motion y sandbox de Chromium).
- **Reauditoría**: con cada versión mayor de Docker Engine o Docker Desktop, o a los 90 días.

## Contexto

El paquete se va a instalar en un PC con **Windows (WSL2)** o en un **Mac Intel**. apple/container solo existe en Mac con chip Apple. Sin otro motor, `evp` se niega a procesar (fail-closed, Principio II) y no sirve.

Hace falta un segundo motor que dé **las mismas garantías**: sin red, disco raíz de solo lectura, usuario sin privilegios, entradas en solo lectura, una sola salida escribible dentro de EVP_HOME e imágenes locales fijadas por digest, sin descargar nada al ejecutar.

## Opciones evaluadas

| Opción | Licencia | Veredicto |
|---|---|---|
| **Docker Desktop** (motor WSL2 en Windows; Mac Intel) | Propietario. El motor es Apache-2.0. Gratis con menos de 250 empleados **y** menos de US$10M | ✅ Elegido por pedido del usuario. **Hay que apagar su telemetría** (ver la guía) |
| **Docker Engine dentro de WSL2** (`docker-ce`) | Apache-2.0, sin telemetría | ✅ Alternativa válida en Windows: es el mismo motor y el mismo código de `evp` |
| Colima (Mac Intel) | MIT | ✅ Válido: habla la misma API de Docker |
| Podman | Apache-2.0 | No elegido: su `--pull`, sus registros y su mapeo de uid sin root se comportan distinto. Necesitaría sus propias pruebas |

## Decisión

1. **Hay un segundo motor, `ContenedorDocker`** (`src/evp/seguridad/motor_docker.py`). Es una subclase de `Contenedor` con la **misma API**, así que el resto del código no cambia.
   - apple/container queda **idéntico**: mismo argv (lo fija una prueba "dorada") y mismas entradas en el lock.
2. **Elección del motor** (`crear_contenedor()` / `por_defecto()`):
   1. `EVP_MOTOR=container|docker` lo fuerza. Cualquier otro valor da error.
   2. Si existe `/usr/local/bin/container` y responde, se usa apple/container.
   3. Si no, y `docker` existe y responde, se usa Docker.
   4. Si ninguno responde, queda el que esté instalado, para que el error diga cómo arrancarlo.
3. **Docker solo se acepta si cumple tres condiciones** (`problemas()`; si falla alguna, `SIN_AISLAMIENTO`):
   - el motor es **local**: socket `unix://`, según `DOCKER_HOST` o el contexto actual. A un motor `tcp://` o `ssh://` ni se le habla, porque los medios se procesarían en otra máquina;
   - el motor corre contenedores **Linux**;
   - el motor tiene **seccomp** activo, no `unconfined`.
4. **El argv de `docker run`** (siempre, armado como lista, sin shell):

   ```
   docker run --rm --pull never --network none --read-only --user 1000:1000
     --cap-drop ALL --security-opt no-new-privileges --ipc private --pids-limit 4096
     --log-driver none --cpus N --memory 8G --memory-swap 8G --tmpfs /tmp:rw,noexec,nosuid,nodev
     --name evp-<12 hex> --env HF_HUB_OFFLINE=1 … (las de ENTORNO_CONTENEDOR)
     --mount type=bind,source=<entrada>,target=/entrada,readonly   (una por entrada)
     --mount type=bind,source=<EVP_HOME/…>,target=/salida          (como mucho una)
     [--entrypoint X] [--interactive] evp.invalid/<imagen>:0.1.0 <argumentos…>
   ```

   **Nunca** van `--privileged`, `--cap-add`, el socket de Docker montado, `seccomp=unconfined`, `-v` ni `docker pull`.
5. **Garantías equivalentes**:

   | Garantía | apple/container | Docker |
   |---|---|---|
   | Sin red | `--network none --no-dns` | `--network none`: solo loopback, así que no hay DNS posible (Docker no tiene `--no-dns`) |
   | Disco raíz | `--read-only` | `--read-only` |
   | Sin privilegios | `--user 1000:1000` | `--user 1000:1000` + `--cap-drop ALL` + `no-new-privileges` |
   | Aislamiento del kernel | una mini VM por contenedor | namespaces, cgroups y seccomp por defecto, dentro de la VM de WSL2 o de Docker Desktop |
   | /tmp | `--tmpfs /tmp` | `--tmpfs /tmp:rw,noexec,nosuid,nodev` |
   | Límites | `--cpus --memory` | `--cpus` (recortado a las CPU del motor; Docker falla si se piden más), `--memory`, `--memory-swap` igual (sin swap) y `--pids-limit 4096` |
   | Imagen | `evp.invalid/…` local, digest de `container image inspect` | `evp.invalid/…` local, `--pull never`, digest = `Id` de `docker image inspect` |
   | Entradas | `--mount …,readonly` | `--mount …,readonly`, con comillas CSV si la ruta lleva coma |
   | Salida | una sola, dentro de EVP_HOME | igual (la misma validación compartida: `validar_montajes`) |
   | Lo que imprime el proceso | — | `--log-driver none`: las transcripciones no quedan en los registros de Docker |

   - **`--mount …,readonly` y no `-v …:ro`**: el efecto es el mismo, pero `-v` crea como root la carpeta de origen si no existe y se confunde con rutas que llevan `:`. `--mount` falla si la ruta no existe.
6. **IMAGENES.lock tiene una entrada por motor.**
   - Las de Docker llevan `"motor": "docker"` y `"plataforma": "linux/amd64"`.
   - Las de apple/container siguen sin ese campo. Cada motor lee **solo** las suyas.
   - Reconstruir reemplaza solo la entrada del mismo motor, así que el mismo paquete sirve en el Mac y en Windows.
7. **Construcción** (`evp entorno construir-imagenes --confirmo`):
   - Se construye con `docker build --progress plain --platform linux/<nativa> --load -f Containerfile -t evp.invalid/<n>:0.1.0 <carpeta>`. Antes se exige un motor válido: nunca se construye en uno remoto.
   - Al registrar se comprueba que `Os/Architecture` de la imagen sea la nativa. Si no (porque quedaría emulada), sale `IMAGEN_OTRA_ARQUITECTURA` y no se registra.
   - Al terminar se apagan los constructores BuildKit aparte (`buildx_buildkit_*`), que tienen red. `evp entorno verificar` los reporta.
8. **Chromium (evp-motion).** Su sandbox necesita crear *user namespaces*. Pero el seccomp por defecto de Docker bloquea `unshare` y `clone(CLONE_NEWUSER)` sin `CAP_SYS_ADMIN`, y `no-new-privileges` anula el ayudante setuid. Las opciones:
   - a) `--cap-add SYS_ADMIN` → rechazada, porque abre muchísimo más.
   - b) `seccomp=unconfined` → rechazada.
   - c) un perfil seccomp propio que permita user namespaces → rechazada por ahora: expone esa superficie del kernel (fuente histórica de escaladas de privilegios) y obliga a mantener una copia del perfil.
   - d) **Elegida: el contenedor queda con el máximo endurecimiento.**
     - Como hoy, `probar_sandbox_chromium` mide al construir si Chromium puede usar su sandbox y lo guarda en `chromium_sandbox`. Con Docker se espera `false`.
     - `sandbox_motion()` se lo pasa al renderizador, que entonces agrega `--no-sandbox`. La frontera pasa a ser el contenedor: sin red, solo lectura, uid 1000, sin capacidades, con seccomp y tope de procesos.
     - El riesgo se acepta porque el HTML lo genera `evp` con recursos locales verificados por sha256, y el lint rechaza `http(s)://`: nunca entra contenido web de terceros.
     - Se revisa si evp-motion llega a cargar contenido externo.
9. **Cifrado del disco** (el chequeo `filevault` de `evp entorno verificar`):
   - en Mac, igual que antes;
   - en WSL lee el estado de BitLocker de `C:` con `powershell.exe`, sin permisos de administrador. Solo pasa con el valor 1 (activo);
   - en otro Linux se confirma a mano.

## Riesgos y cómo detectarlos

1. **Las dependencias de tres imágenes están fijadas solo para arm64** (lo más importante).
   - `evp-alineador`, `evp-vision` y `evp-voz` se exportaron con `environments = ["… platform_machine == 'aarch64'"]`. Cada línea de su `requirements.txt` lleva esa marca.
   - En x86_64, pip las **saltaría todas en silencio**, y `--require-hashes` no lo nota porque no instala nada. evp-alineador y evp-voz saldrían "construidas" y fallarían al usarse; evp-vision falla al construir por su prueba de `import`.
   - **Detección**: `arquitecturas_fijadas()` en `construir_imagenes`. En x86_64 las omite con un aviso claro y, con `--solo`, se niega (`RECETA_OTRA_ARQUITECTURA`).
   - **Arreglo** (con red y con el OK del usuario):
     1. Agregar `"sys_platform == 'linux' and platform_machine == 'x86_64'"` a `environments` en cada `pyproject.toml`.
     2. `uv lock` y `uv export --format requirements-txt --no-emit-project --frozen > requirements.txt`. En evp-voz hay que conservar las exclusiones a mano de su cabecera.
     3. Comprobar que existan las ruedas `torch …+cpu` x86_64 en el índice CPU de PyTorch.
     4. Reconstruir.
   - `evp-sonido` ya es universal (sin marcas), y `evp-media` y `evp-motion` no usan pip.
2. **Imágenes base de otra arquitectura.** Si un digest de `FROM` fuera de un manifiesto solo arm64 (y no de un índice multiplataforma), en amd64 la construcción fallaría o quedaría emulada. **Detección**: `--platform` nativo más la comprobación de `Architecture` al registrar.
3. **whisper.cpp se compila con `GGML_NATIVE=ON`**, es decir, para la CPU del equipo que construye (AVX2/AVX-512). La imagen no se copia entre PCs: se construye en cada uno.
4. **Versión fijada de Chromium** (`154.0.8037.57-1~deb13u1`, repositorio de seguridad de Debian). Si Debian la reemplaza, la construcción falla en cualquier arquitectura y hay que re-fijarla.
5. **uid 1000.**
   - En WSL2 los montajes conservan los uid de Linux. Si el usuario de Ubuntu no es el 1000, el contenedor no puede escribir en `/salida`.
   - **Detección**: `id -u` debe dar `1000`, que es lo normal para el primer usuario de WSL.
   - En Docker Desktop para Mac no pasa, porque el uso compartido de archivos traduce el dueño.
6. **Kernel compartido.** Docker aísla menos que una mini VM por contenedor. Lo compensan `--cap-drop ALL`, seccomp, `no-new-privileges`, el uid sin privilegios, `--read-only` y `--pids-limit`. La VM de WSL2 o de Docker Desktop separa todo eso de Windows o macOS.
7. **Quien habla con el socket de Docker manda en esa VM.**
   - Nunca expongas el motor en `tcp://localhost:2375`; `evp` igual lo rechaza.
   - Un socket `unix://` reenviado a otra máquina (`ssh -L`) no se puede distinguir de uno local: no lo configures.
8. **Telemetría y licencia de Docker Desktop.**
   - Hay que desmarcar «Send usage statistics», no iniciar sesión y no usar Docker AI ni extensiones.
   - Necesita licencia de pago si la empresa supera los 250 empleados o los US$10M.
   - Alternativa sin telemetría: Docker Engine dentro de WSL2.
9. **Memoria.** `--memory 8G`: si la VM de Docker tiene menos, el kernel mata procesos (OOM). Hay que subir la memoria en Docker Desktop → Resources o en `.wslconfig`.
10. **Rutas.**
    - EVP_HOME debe vivir dentro de WSL (`/home/<usuario>/EditorVideosPro`); `/mnt/c` es muy lento.
    - Google Drive para escritorio (`G:`) hay que montarlo en WSL con drvfs. **Falta probarlo.**
11. **`/tmp` sin permiso de ejecución.** El tmpfs de Docker ya es `noexec` por defecto. Si una herramienta necesitara ejecutar desde `/tmp`, fallaría con «Permission denied». Se arregla en la imagen, nunca quitando `noexec`.
12. **`--log-driver none`.** `docker run` recibe la salida por *attach*, que no depende del driver de registros. Lo confirma la prueba de humo: `verificar` lee `SIN_RED` del stdout del contenedor.

## Consecuencias

- **A favor**:
  - el mismo código y las mismas reglas en Windows, Mac Intel y Mac con chip Apple;
  - sigue siendo fail-closed;
  - apple/container no cambia;
  - hay controles nuevos (motor local, seccomp, arquitectura) que apple/container no necesitaba.
- **En contra**:
  - el aislamiento es más débil, porque el kernel es compartido;
  - Chromium corre sin su sandbox interno con Docker;
  - alineador, visión y voz no funcionan en x86_64 hasta re-fijar sus hashes;
  - Docker Desktop trae su licencia y su telemetría.

## Verificación

- `tests/unit/test_motor_docker.py` corre sin Docker, con `subprocess` falso. Cubre:
  - el argv completo;
  - los controles negativos: escritura, salida, red, digest, nombre, imagen alterada, sin descarga y motor remoto;
  - la elección del motor;
  - la construcción y el registro por motor;
  - la arquitectura;
  - BitLocker;
  - la prueba dorada de apple/container.
- **En el equipo real**:
  - `uv run evp entorno verificar`: `container_activo` y `contenedor_sin_red` deben pasar;
  - la prueba de humo de `docs/INSTALAR_docker.md`.
