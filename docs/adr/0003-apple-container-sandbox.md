# ADR-0003 — apple/container como sandbox de procesamiento e imágenes base de Debian

- **Estado**: Aceptado
- **Fecha**: 2026-09-27
- **Aprobación del usuario**: 2026-09-27. El usuario autorizó instalar un runtime de contenedores («si quieres instala docker, tranquilo»); se eligió el equivalente oficial de Apple.
- **Reauditoría**: con cada versión mayor de apple/container, o a los 90 días.

## Contexto

La constitución (Principio II) exige que los renders y el procesamiento de medios de clientes corran **aislados y sin red**. En el Mac no había ningún runtime de contenedores instalado.

## Opciones evaluadas (2026-09-27)

| Opción | ★ / licencia | Uso comercial | Veredicto |
|---|---|---|---|
| **apple/container 1.4.1** | 50,3k★ · Apache-2.0 · oficial de Apple | Gratis | ✅ Elegido |
| Docker Desktop | Propietario (el motor es Apache) | Gratis solo con <250 empleados **y** <US$10M | Descartado: no es open source y trae telemetría |
| OrbStack | Propietario | **De pago**: US$8/usuario/mes (orbstack.dev/pricing) | Descartado |
| Colima + Lima | 31k★ MIT / 22k★ Apache | Gratis | Alternativa válida, pero requiere Homebrew |

## Verificación de la instalación

- **Paquete**: `container-1.4.1-installer-signed.pkg`, con SHA-256 `c0d2716afefbb194c93fae662e9cae7cc186bcbcf746816608ec673dd648a6a4`. Coincide con el digest que publica el release de GitHub.
- **Firma**: "Developer ID Installer: Apple Inc. - Containerization (UPBK2H6LZM)", **notarizado** por Apple y aceptado por Gatekeeper.
- **Pruebas de aislamiento**:
  - `--network none` da "Network unreachable" incluso por IP directa;
  - `--read-only` impide escribir en el disco raíz;
  - `--user 1000:1000` corre sin privilegios.

## Decisión

1. Todo el procesamiento de medios corre en apple/container con estas opciones:

   ```
   --network none --no-dns --read-only --user 1000:1000 --rm --cpus N --memory M
   ```

   Los originales y los modelos se montan en solo lectura. Si el servicio no está disponible, el render **se niega** (fail-closed).
2. **Imágenes base**: `debian:trixie-slim` y `python:3.12-slim-trixie` oficiales, **fijadas por digest** en `contenedores/IMAGENES.lock`, con repositorios apt firmados.

   El repo de GitHub de estas imágenes tiene menos de 5k★ (docker-library/python 2,8k★), pero Debian y el programa Docker Official Images son un estándar de la industria. Se aceptan como **excepción de estándar de industria**, porque la alternativa sería construir un sistema base desde cero.
3. La red solo se usa al **construir** imágenes (`evp entorno construir-imagenes --confirmo`), nunca en tiempo de trabajo.

## Consecuencias

- **A favor**: aislamiento fuerte (una máquina virtual por contenedor) sin instalar herramientas de medios en el host.
- **En contra**: sin aceleración por hardware (Metal o VideoToolbox) dentro del contenedor, así que el rendimiento se vigila con SC-006. El plan B es whisper.cpp en el host bajo Seatbelt sin red, y requeriría un ADR nuevo.
