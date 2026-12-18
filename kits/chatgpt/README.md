# Kit para ChatGPT: proyecto compartido

Los GPT personalizados se retiraron en todos los planes el 11 de diciembre de 2026 (centro de ayuda de OpenAI, artículo 8554397). El reemplazo para el equipo es un **proyecto** de ChatGPT: instrucciones fijas más archivos de consulta, compartido con quien lo necesite.

## Crear el proyecto (una sola vez, lo hace el responsable de marca)

1. En ChatGPT, barra lateral, **Proyectos**, **Nuevo proyecto**. Nombre: `Capptus 2027 · Marca`.
2. Abre la configuración del proyecto, **Instrucciones**, y pega todo el texto de `instrucciones-proyecto.md`.
3. En **Archivos** sube estos cuatro, descargados del repo:
   - `DESIGN.md`
   - `tokens/capptus-2027.json`
   - `tokens/pairs.json`
   - `docs/guia-rapida.md`
4. Comparte el proyecto con el equipo desde el botón **Compartir**.

Planes: Free admite 5 archivos por proyecto, Plus 25, Pro y Business 40. Cuatro caben en todos.

## Usarlo

- Abre un chat dentro del proyecto. Pide la pieza y di el formato: lámina, post, historia o documento.
- ChatGPT no tiene las fuentes ni los SVG de las mareas. Úsalo para texto, estructura y revisión. El diseño final se arma en Canva o Figma.

## Cuando cambien los tokens

Vuelve a generar con `python3 scripts/build_kits.py`, reemplaza el texto de **Instrucciones** y vuelve a subir los archivos que cambiaron.
