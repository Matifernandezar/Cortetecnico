# Ep. 01 · Cables submarinos de internet

## 1. Guion de locución
```text
Internet cruza el océano por una manguera como esta.

Es un cable igual de fino, con luz por dentro. Un láser la dispara por fibras como cabellos. Así viaja el noventa y nueve por ciento de los datos entre países.

Pero la luz se debilita en el camino. Por eso, cada setenta kilómetros, más o menos, un repetidor la amplifica en el fondo marino.

¿Y quién alimenta al repetidor? El propio cable. Un tubo de cobre lleva miles de voltios desde la costa. Alambres de acero aguantan los tirones.

¿Su mayor amenaza? Las anclas y las redes de pesca. Hay unas doscientas averías al año. Si un cable se corta, el tráfico busca otra ruta. Entonces un barco sube los dos extremos y los une, fibra por fibra.

Si hoy se cortaran los cables de tu país, ¿qué dejaría de funcionar primero en tu casa?
```
145 palabras · ≈ 58 s a 2,5 palabras/s (48 s con una voz rápida)

## 2. Escenas
### Escena 1 · Gancho · 0–3,6 s (cuadros 0–108)
- **Se ve:** el cable de aguas profundas en diagonal, con la funda titanio `#2A3441` entera. En el cuadro 12 el plano de corte la recorre y deja las capas escalonadas, con la cara cortada en `#E6EDF3` y las fibras encendidas en `#00E5FF`.
- **Cámara y transición:** arranca cerca y ya en movimiento; entra por la punta cortada hasta que las fibras llenan el cuadro. Pasa a la escena 2 atravesando el tubo central, sin corte.
- **Texto en pantalla:** `2 CM DE GROSOR`

### Escena 2 · Mecanismo 1 · 3,6–16 s (cuadros 108–480)
- **Se ve:** el interior del tubo de fibras. Pulsos `#00E5FF` corren hacia el fondo; en «noventa y nueve» la cámara sale y aparece un globo de titanio con líneas cian entre continentes.
- **Cámara y transición:** viaja a la par de un pulso y retrocede hasta ver el globo. En Remotion, el contador sube de 90 % a 99 % con la palabra. Pasa siguiendo una de las líneas hacia el mar.
- **Texto en pantalla:** `LUZ LÁSER` → `99 % DE LOS DATOS`

### Escena 3 · Mecanismo 2 · 16–25,6 s (cuadros 480–768)
- **Se ve:** el cable sobre el lecho marino. El pulso pierde brillo hasta el 25 %, entra al repetidor (cilindro de titanio con media carcasa abierta) y sale otra vez a pleno `#00E5FF`.
- **Cámara y transición:** desplazamiento lateral a la velocidad del pulso, con freno suave sobre el repetidor en «amplifica». Pasa con un barrido del plano de corte sobre el cable.
- **Texto en pantalla:** `REPETIDOR` → `CADA ~70 KM · 43 MI`

### Escena 4 · Mecanismo 3 · 25,6–35,6 s (cuadros 768–1068)
- **Se ve:** otra vez el corte escalonado. El tubo conductor se enciende con una línea `#00E5FF` que llega desde la costa y toca el repetidor; en «acero» se iluminan en `#E6EDF3` los catorce alambres.
- **Cámara y transición:** órbita de 40° alrededor del cable, de la capa conductora a la de acero. Termina subiendo por el cable hacia una sombra que entra desde arriba.
- **Texto en pantalla:** `COBRE: ENERGÍA` → `ACERO: RESISTENCIA`

### Escena 5 · Punto de falla · 35,6–51,2 s (cuadros 1068–1536)
- **Se ve:** corte seco. Un ancla de titanio engancha el cable, que se tensa y se tiñe de `#FF5722` desde el punto de contacto; al cortarse, el cian se apaga hacia los dos lados. Después, tres líneas cian rodean el tramo cortado y dos extremos suben hasta alinearse; cada fibra unida vuelve de naranja a cian.
- **Cámara y transición:** sacudida corta (6 cuadros) en el tirón, giro lento alrededor de la rotura y acercamiento macro al empalme. Pasa cuando se enciende la última fibra.
- **Texto en pantalla:** `ANCLAS Y REDES` → `~200 AVERÍAS AL AÑO` → `EMPALME`

### Escena 6 · Cierre · 51,2–58 s (cuadros 1536–1740)
- **Se ve:** el cable reparado, entero y pulsando en `#00E5FF`. En los últimos 20 cuadros la funda se cierra y queda igual que en el cuadro 0.
- **Cámara y transición:** retroceso lento hasta el encuadre inicial, para que el video se repita sin salto.
- **Texto en pantalla:** `¿QUÉ SE APAGA PRIMERO?`

## 3. Prompt para Blender 3D
```text
ESCENA Y RENDER
Blender 4.2 o superior, Cycles, 1080×1920, 30 fps, cuadros 0–1740. 1 unidad = 1 cm.
Color Management: View Transform "Standard", Look None, Exposure 0, Gamma 1. Mundo de color plano #0B1117, fuerza 1.
Estilo: clean cutaway industrial, superficies mate, sin texturas de suciedad, fondo vacío.

GEOMETRÍA PRINCIPAL (cable de aguas profundas, eje X, de x = -15 a x = 4.6)
- FUNDA: tubo, radio exterior 1.00, interior 0.56 (polietileno).
- CONDUCTOR: tubo, radio exterior 0.56, interior 0.49 (cobre).
- ACERO_00…13: 14 cilindros de radio 0.085, en anillo de radio 0.39.
- TUBO_FIBRAS: tubo, radio exterior 0.30, interior 0.25.
- FIBRA_0…7: 8 cilindros de radio 0.035 en anillo de radio 0.13; sobresalen 0.5 de la punta (fuera de escala: las reales son más finas).
- REPETIDOR: cilindro de radio 3 y largo 14 con extremos cónicos, media carcasa abierta y 8 módulos internos.
- ANCLA: genérica, sin marca, caña de 40 y dos uñas. LECHO: plano ondulado de 400×400.

CORTE
Un cubo por capa (CORTE_FUNDA, CORTE_CONDUCTOR, CORTE_TUBO), Boolean Difference, solver Exact, Materials "Transfer".
Cada cubo quita el cuarto que mira a cámara (y < 0, z > 0) desde x = -4.0 (funda), -1.6 (conductor) y 2.6 (tubo de fibras) hasta la punta.
Los alambres de acero de ese cuarto terminan en x = 0.9. Resultado: capas escalonadas, cada una visible.

MATERIALES (Principled BSDF)
- TITANIO #2A3441: metallic 0.3, roughness 0.55 → FUNDA, TUBO_FIBRAS, REPETIDOR, ANCLA.
- HUMO #E6EDF3: metallic 0, roughness 0.6 → cubos de corte y tapas de la punta (cara cortada).
- CONDUCTOR #E6EDF3: metallic 0.9, roughness 0.3. No usar color cobre: se confunde con el naranja de falla.
- ACERO #8C98A6: metallic 0.9, roughness 0.35.
- SEÑAL #00E5FF: base negra, emisión 1.0, specular 0 → fibras y pulsos.
- FALLA #FF5722: igual que SEÑAL. Mezclar SEÑAL→FALLA con un valor animable "falla" de 0 a 1.

ILUMINACIÓN (Area, todas apuntando al origen)
- CLAVE (-2, -11, 9), 1800 W, tamaño 5, blanca.
- RELLENO (13, -3, 1), 700 W, tamaño 5, #EBF6FF: ilumina la punta cortada.
- CONTORNO_DER (2, 9, 6), 2200 W, tamaño 3, #DAF6FF.
- CONTORNO_IZQ (-3, -5, -9), 900 W, tamaño 4, #DAF6FF.

CÁMARA
Perspectiva, 90 mm, sensor vertical de 36 mm. Posición (15.4, -15.1, 14.9) mirando a (0.3, 0, 0): 35° de elevación, 45° de giro, distancia 26.
Girar la cámara 32° sobre su eje para que el cable cruce el cuadro en diagonal empinada.

ANIMACIÓN CLAVE
- 0–12: funda cerrada. 12–40: los cubos de corte entran desde la punta hasta su x final, con 4 cuadros de diferencia (ease out).
- 40–108: la cámara avanza de distancia 26 a 4 hacia la punta (ease in-out).
- 108–480: pulsos de largo 1.2 recorren las fibras a 12 unidades/s; en 330–400 aparece el globo.
- 480–768: el pulso baja de emisión 1.0 a 0.25 y vuelve a 1.0 al salir del REPETIDOR (cuadro 700).
- 768–1068: órbita de 40°; línea cian sobre el CONDUCTOR en 840–930; ACERO sube a #E6EDF3 en 1010.
- 1068–1200: el ANCLA entra desde arriba y engancha en 1100; el cable flexiona 3 unidades; "falla" pasa de 0 a 1.
- 1200–1536: separación de 6 unidades, rutas alternativas, extremos que se alinean y "falla" vuelve a 0 fibra por fibra.
- 1536–1740: retroceso al encuadre inicial; el corte se cierra en 1720–1740.

POSTPROCESO
Glare tipo Bloom, umbral 0.9, mezcla baja, solo sobre SEÑAL y FALLA. Entregar un clip por escena para montar textos y subtítulos en Remotion.

EVITAR
Vista AgX o Filmic (apagan la paleta), cámara ortográfica, logos o marcas, agua turbia, peces, partículas decorativas, naranja antes del cuadro 1068.
```

## 4. SEO de publicación
- **Títulos:**
  1. Internet no está en la nube: está bajo el mar
  2. ¿Qué hay dentro de un cable submarino?
  3. El ancla que puede desconectar a un país
- **Descripción:**
  Casi todos los datos entre países cruzan el océano por cables del grosor de una manguera.
  Así funcionan por dentro los cables submarinos de fibra óptica, y esto pasa cuando uno se corta.
- **Hashtags:** #CorteTecnico #Ingenieria #CablesSubmarinos #FibraOptica #Internet

**Respaldo:**
- «Noventa y nueve por ciento de los datos entre países»: la UIT habla de más del 99 % de los intercambios internacionales de datos ([UIT, 2024](https://www.itu.int/en/mediacentre/Pages/PR-2024-11-29-advisory-body-submarine-cable-resilience.aspx)).
- Grosor de manguera y fibras como cabellos: [TeleGeography](https://www2.telegeography.com/submarine-cable-faqs-frequently-asked-questions); ≈ 20 mm sin coraza, [Kentik](https://kentik.com/blog/diving-deep-into-submarine-cables-undersea-lifelines-of-internet-connectivity). Cerca de la costa lleva coraza y es más grueso.
- Repetidores: tramos típicos de 40 a 90 km según el sistema ([Fujitsu](https://www.fujitsu.com/global/documents/about/resources/publications/fstj/archives/vol35-1/paper05.pdf)); por eso «setenta, más o menos».
- Alimentación desde la costa por el conductor del cable: [patente US 7,233,744](https://patents.google.com/patent/US7233744). La cifra exacta (hasta ≈ 15 kV) apareció solo en un resumen de búsqueda; el guion dice «miles de voltios».
- Averías: 199 por año de promedio entre 2010 y 2024 ([Submarine Networks](https://www.submarinenetworks.com/en/nv/insights/statistics-on-subsea-cable-fault-and-repair)); entre 70 y 80 % por actividad humana accidental, sobre todo pesca y anclas ([ICPC](https://iscpc.org/news/media-enquiries/)).
- Reparación: se recuperan los dos extremos y se empalman a bordo ([Hackaday](https://hackaday.com/2024/07/30/undersea-cable-repair)).
- **Sin confirmar en el texto original:** las páginas se consultaron por búsqueda, no completas (la red del entorno las bloquea). Conviene abrir UIT e ICPC antes de publicar.
- El título 3 es el más fuerte y el más discutible: vale para países con uno o dos cables.
