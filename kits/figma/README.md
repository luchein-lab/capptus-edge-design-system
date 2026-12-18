# Kit para Figma

Archivo: **Capptus 2027 · Sistema de marca**, en el equipo de Figma de Capptus.

## Qué trae

- **Variables**
  - `Capptus · Paleta`: `paleta/<color>` con los ocho colores (sintaxis web `var(--c-<color>)`), y `derivado/*` oculto para los tonos de apoyo.
  - `Capptus · Superficie`: `<superficie>/<rol>` con roles `fondo`, `tinta`, `secundario`, `linea`, `enlace`, `foco`, `punto` y `etiqueta`. Todo apunta a la paleta. Elige la superficie y los colores del texto salen solos.
  - `Capptus · Medidas`: `espacio/*`, `radio/*` (control 12, tarjeta 24, panel 44, pastilla 999) y `formato/*`.
- **Estilos de texto**: `Lámina/*`, `Social/*` y `Documento/*`, con Syne Bold e Inter.
- **Componentes**: las siete mareas (`Marea/flood`, `ebb`, `flood-wide`, `ribbon`, `ribbon-night`, `chart`, `handoff`), con los colores amarrados a las variables.
- **Hoja de marca**: paleta, tipografía y las cinco reglas en una página.

## Cómo usarlo

Mientras el equipo de Figma esté en plan Starter no se puede publicar como biblioteca ni usar modos en las variables. Por eso:

1. Duplica el archivo para cada proyecto (menú del archivo, **Duplicar**), o copia y pega las mareas y estilos al archivo de trabajo.
2. Las superficies son variables planas (`night/tinta`, `blue/tinta`) en vez de modos.

Con el plan Professional se publica como biblioteca y cada archivo la importa; las variables pueden pasar a modos claro, profundo y noche.

## Reglas en Figma

- Rellena con variables, nunca con un hex suelto.
- Las mareas no se redibujan ni se recolorean: se escalan o se recortan.
- Si `scripts/build_tokens.py` cambia un valor, actualiza la variable con el mismo nombre.
