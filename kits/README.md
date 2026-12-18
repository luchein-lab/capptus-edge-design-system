# Kits por herramienta

Cada kit le da a una herramienta las mismas reglas de marca Capptus 2027. Los textos de `claude/`, `antigravity/` y `chatgpt/` se generan con `python3 scripts/build_kits.py` a partir de `kits/_fuente/reglas-base.md` y de `tokens/capptus-2027.json`. No los edites a mano: cambia la fuente o los tokens y vuelve a generar. `python3 scripts/check_project.py` avisa si un kit quedó viejo.

| Herramienta | Qué instalar | Dónde |
|---|---|---|
| Claude (Claude Code y proyectos) | La skill `capptus-marca` y el fragmento para el `CLAUDE.md` del repo del equipo | `claude/` |
| Antigravity | Una regla de espacio de trabajo, siempre activa | `antigravity/` |
| ChatGPT | Un proyecto compartido con instrucciones y cuatro archivos | `chatgpt/` |
| Canva | Kit de marca (colores, fuentes, logo) y plantillas | `canva/` |
| Figma | Archivo con variables, estilos de texto y mareas como componentes | `figma/` |

## Claude

1. Copia la carpeta `claude/capptus-marca/` a `.claude/skills/capptus-marca/` del repo del equipo (o súbela como skill en Claude).
2. Pega `claude/CLAUDE-fragmento.md` al final del `CLAUDE.md` del repo.
3. Prueba: pide "una lámina de portada para Capptus" y revisa que use Night sobre los acentos y una marea del repo.

## Antigravity

1. En la raíz del proyecto crea `.agents/rules/` si no existe.
2. Copia `antigravity/capptus-marca.md` ahí. Ya trae `trigger: always_on`.
3. La regla pesa menos de 24,000 caracteres, el límite por archivo.

## ChatGPT

Los GPT personalizados se retiraron el 11 de diciembre de 2026. El kit es un proyecto compartido. Pasos en `chatgpt/README.md`.

## Canva y Figma

Canva y Figma no leen archivos de texto como reglas: el kit es un archivo de diseño ya armado y una lista de configuración. Pasos en `canva/README.md` y `figma/README.md`.
