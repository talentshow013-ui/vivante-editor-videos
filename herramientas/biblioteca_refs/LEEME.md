# biblioteca_refs: herramientas para armar NUESTRAS skills tipo Glow desde las refs de Juan

- `fotos.py <video> <codigos_tiempos.json> <salida>`: por cada código, 3 cuadros de la ref (antes · pico · después). Corre en evp-media sin red. La salida tiene que estar en EVP_HOME; luego se copia a la skill.
- `comparar.py <video> <t1,t2,t3> <carpeta_png> <p1,p2,p3> <salida.jpg>`: REF arriba, NUESTRO abajo.
- La página `biblioteca.html` de cada skill se regenera leyendo las tablas de `videos/*/FICHA.md`. El generador está en el acta del 30-nov y en el piloto DgP3.

Skill: `.claude/skills/efectos-texto/biblioteca/`. Código de cada video: `motion_kit/componentes/biblioteca/<id>.js`.
