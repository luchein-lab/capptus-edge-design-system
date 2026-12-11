# Guía rápida del sistema Capptus 2027

vigente al 2026-12-11. Una página para diseño y contenido. El sistema completo está en `DESIGN.md`; la referencia visual, en `index.html`.

## Antes de abrir Figma, Pitch o Canva

1. **Elige el mundo.** Claro (Ocean Mist, con White Sand para alternar), profundo (Cortez Blue) o noche (Desert Night). El mundo decide los colores del texto: no los elijas a mano.
2. **Un azul por vista.** Capptus Blue es la señal: el botón principal, el punto, la línea. Su letra siempre es Desert Night, nunca blanca.
3. **Los acentos son fondos.** Desert Clay (retail), Cactus Bloom (la persona) y Oasis (hotelería) llenan una tarjeta, una banda o una lámina completa. Nunca un botón, un enlace ni un párrafo.
4. **Syne para la idea, Inter para los hechos.** Syne solo en negrita y solo en títulos, etiquetas y cifras. Todo lo que se lee de corrido, en Inter.
5. **Escribe primero en español.** El texto en español es más largo: si el diseño solo funciona en inglés, está roto.

## Las firmas

| Firma | Cómo se usa |
|---|---|
| La marea | La línea con volumen: bandas de la paleta que siguen un camino. Entra siempre por un borde, nunca lleva texto encima y va una por vista. Se toma de `assets/tides/`, no se dibuja a mano |
| Las barras | Las tres barras del logo, solas, significan que un agente está trabajando. Quietas, con las proporciones del logo; se mueven solo mientras el agente habla |
| La etiqueta con punto | Minúsculas, Syne, un disco azul detrás de la primera letra. Una por sección, a la izquierda |
| La línea | Un trazo azul, puntas redondas. Muestra cómo viaja una solicitud de un cliente a una persona. Una por idea |
| El dibujo de traspaso | Contorno en Desert Night, rellenos planos de acento, la línea azul que lo cruza. Cada paso con su persona o sistema. "Ilustrativo" si es inventado |
| La tarjeta de prueba | Fondo de acento, una cifra en Syne, qué mide, y la fuente abajo. Sin fuente no hay tarjeta |
| Baja | Costa, desierto, cardón. Es atmósfera: nunca un cliente, un proyecto ni un lugar donde trabajamos |

## Degradados, íconos y fotos

- **Degradados:** son el clima, no la idea. Se elige uno de los 18 de la biblioteca (claro, azul profundo, carbón). Nunca uno nuevo, nunca texto encima, nunca delante de una marea.
- **Íconos ilustrativos:** dibujados a mano, como los siete de The Capptus Way, y solo grandes (64 px o más).
- **Íconos funcionales:** trazo de 24 px, grosor 1.75, puntas redondas, color de la tinta. Solo para acciones de interfaz. Borradores en `assets/icons/ui/`.
- **Fotos:** tres registros. Lugar (Baja amplia), materia (la línea y la marea hechas papel o vidrio en el paisaje) y personas (solo fotos reales, con consentimiento). Las de lugar y materia hoy son generadas y llevan el crédito "Capptus concept imagery".

## Medidas por formato

| Formato | Lienzo | Margen | Título | Texto |
|---|---|---|---|---|
| Lámina de deck | 1920 x 1080 | 96 px | Syne 72 (portada 128) | Inter 28, nunca menos de 24 |
| Post | 1080 x 1080 o 1080 x 1350 | 64 px | Syne 88, abajo a la izquierda | Inter 30 |
| Historia | 1080 x 1920 | 64 px; nada de texto en los 250 px de arriba ni los 340 de abajo | Syne 88 | Inter 30 |
| Documento | Carta o A4 | 22 mm | Syne 30 pt | Inter 10.5 pt |

El post sigue el marco del Color Atlas: logo arriba a la izquierda, folio arriba a la derecha ("2027 / 06"), la idea abajo a la izquierda, un solo campo en medio.

## Antes de entregar

- [ ] Tapé el logo: ¿podría ser de otra marca? Si sí, no está lista.
- [ ] Un solo botón azul, con letra Desert Night.
- [ ] Ningún texto directo sobre una foto o un degradado sin placa.
- [ ] Cada cifra tiene su fuente al lado; lo inventado dice "Ilustrativo".
- [ ] Ninguna persona generada con IA aparece como cliente, equipo o resultado.
- [ ] El logo está igual que el archivo maestro: sin recolorear, estirar ni redibujar.
- [ ] Sin rayas largas en el texto.

## Dónde están los archivos

- Logos: `assets/logo/` (original, negativo y las barras).
- Fuentes: `assets/fonts/` (Syne y Inter, licencia OFL, se pueden instalar).
- Colores para Figma o código: `tokens/capptus-2027.json`.
- Mareas: `assets/tides/` (SVG listos para Figma, Pitch o Canva).
- Íconos: `assets/icons/way/` y `assets/icons/ui/`.
- Muestras de degradados y fotos: `assets/grounds/` y `assets/imagery/`. Los juegos completos están en la carpeta de marca de Capptus 2027 y en `capptus-image-bank`.
