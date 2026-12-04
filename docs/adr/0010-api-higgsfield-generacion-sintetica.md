# ADR-0010 · API de Higgsfield para generar escenas sintéticas (excepción de red)

- **Estado:** aceptada (2026-10-10), a pedido explícito del usuario.
- **Contexto:** el usuario rechazó el video 04 v1 («se ve muy IA, no se ve diferente»). Pidió escenas 3D tipo Pixar a pantalla completa (gente esperando, funcionarios, un ganador feliz) generadas con Higgsfield, y conectarlo por API con sus credenciales.
- **Decisión:**
  - Se usa el SDK oficial `higgsfield-client==0.2.0`, más `python-dotenv==1.2.4`, en un **grupo aparte** (`uv run --group higgsfield …`). El núcleo del editor sigue sin red.
  - Solo se habla con `api.higgsfield.ai` y con su CDN de resultados. No se envían caras, voces ni datos de clientes: solo prompts de texto y nuestras propias imágenes clave generadas.
  - **Credenciales:** `HF_KEY` vive en `.env.local` / `.env`, que están en `.gitignore` y en el `deny` de lectura de Claude Code. Se cargan al ejecutar y nunca se imprimen ni se registran.
  - Lo que se descargue se valida (tipo y tamaño) y se re-codifica dentro de evp-media (sin red) antes de usarlo.
  - Todo lo generado se declara como contenido sintético y no imita a personas reales ni muestra logos reales de entidades.
  - Cada generación es **facturable**: solo se lanza cuando el usuario lo pide.
- **Consecuencias:** es la primera dependencia con red del proyecto. Si se filtra la clave, se rota en console.higgsfield.ai.
