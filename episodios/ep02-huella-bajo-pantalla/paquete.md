# Ep. 02 · Lector de huella bajo la pantalla (óptico y ultrasónico)

## 1. Guion de locución
```text
Hay teléfonos que no fotografían tu huella: la escuchan.

Bajo el vidrio está el panel que forma la imagen. Y debajo, escondido, el sensor. Hay dos tipos: uno mira y otro escucha.

El óptico mira. La pantalla ilumina tu dedo, el reflejo vuelve entre los píxeles y una lente lo enfoca. Sale una foto en dos dimensiones, sin relieve.

El ultrasónico sí mide el relieve. Dispara un pulso de sonido inaudible. La cresta absorbe una parte; el surco, lleno de aire, lo devuelve casi entero. Esos ecos arman un mapa en tres dimensiones.

Ahora empapa el dedo: el agua llena los surcos y el eco se aplana. Al secarlo, vuelve. Un vidrio templado grueso o mal pegado también lo deforma. Y el óptico es más fácil de engañar con una copia plana.

¿Cuál prefieres para tu teléfono: huella en pantalla, botón lateral o desbloqueo facial?
```
145 palabras · 51,9 s de voz medidos (Tony, 2,79 palabras/s) · ≈ 57 s de video con el respiro y el final de las cuentas

**Voz generada:** [narracion.mp3](narracion.mp3) (ElevenLabs, `eleven_multilingual_v2`, ajustes propios de la voz) y [narracion-tiempos.json](narracion-tiempos.json) (inicio y fin de cada palabra, para los subtítulos). Las marcas de abajo salen de este audio, no de la estimación del revisor.

## 2. Escenas
### Escena 1 · Gancho · 0–3,1 s (cuadros 0–94)
- **Se ve:** la yema apoyada sobre un teléfono cerrado, todo en titanio `#2A3441` sobre `#0B1117`. El plano de corte atraviesa dedo y teléfono, la cara cortada queda en `#E6EDF3` y las capas se separan. En «escuchan» suben tres frentes de onda `#00E5FF` desde el sensor.
- **Cámara y transición:** arranca en movimiento y se mete hacia el punto de contacto. Pasa a la escena 2 atravesando el vidrio, sin corte.
- **Texto en pantalla:** `NO ES UNA FOTO` → `ES SONIDO`

### Escena 2 · Mecanismo 1 · 3,1–11,5 s (cuadros 94–345)
- **Se ve:** el sándwich en corte escalonado: vidrio, panel OLED con su matriz de píxeles y sensor. Cada capa se ilumina en `#E6EDF3` cuando la nombra la voz. En «uno mira» aparece la lente sobre el sensor; en «otro escucha», la lente se va y sale un frente de onda `#00E5FF`.
- **Cámara y transición:** baja capa por capa como un ascensor, siempre en isométrica, y frena en el sensor. Pasa cuando la lente vuelve y se enciende el panel.
- **Texto en pantalla:** `VIDRIO` → `PANEL OLED` → `SENSOR`

### Escena 3 · Mecanismo 2 · 11,5–21,2 s (cuadros 345–635)
- **Se ve:** se encienden los píxeles bajo el dedo y salen rayos rectos `#00E5FF` hacia la yema. Rebotan, cruzan el panel entre los píxeles y la lente los junta sobre el sensor. En «foto» la lente se desvanece y queda la huella impresa en líneas cian, plana.
- **Cámara y transición:** sigue un rayo de ida y vuelta. En «sin relieve» baja hasta quedar casi rasante (14°) y se nota que la foto no tiene espesor. Pasa desde ese mismo ángulo: la huella plana es el punto de partida de la escena 4.
- **Texto en pantalla:** `ÓPTICO: LUZ` → `FOTO 2D`

### Escena 4 · Mecanismo 3 · 21,2–34,6 s (cuadros 635–1037)
- **Se ve:** tres frentes de onda `#00E5FF` suben del sensor hasta la yema. Primer plano del corte: bajo cada cresta vuelve un eco fino y tenue; bajo cada surco, uno grueso y a pleno cian. En «mapa» los ecos golpean el sensor y la huella plana se levanta como malla 3D.
- **Cámara y transición:** sube con el pulso, se detiene en macro sobre crestas y surcos, y retrocede al encuadre base mientras la malla gana altura. Pasa con corte seco.
- **Texto en pantalla:** `ULTRASONIDO` → `CRESTA: ECO DÉBIL` → `SURCO: ECO FUERTE` → `MAPA 3D`

### Escena 5 · Punto de falla · 34,6–47 s (cuadros 1037–1411)
- **Se ve:** tres golpes.
  1. El agua llena los surcos, todos los ecos quedan iguales y pasan de cian a `#FF5722`; la malla se aplana. En «al secarlo» se retira el agua y la malla vuelve a levantarse en cian.
  2. Baja un vidrio templado grueso, pegado solo por los bordes. La bolsa de aire se enciende en `#FF5722`, los ecos rebotan ahí y la malla se deforma otra vez.
  3. Vuelve la lente. En lugar del dedo hay una lámina lisa con una huella impresa, y la foto del sensor óptico se enciende en `#FF5722`.
- **Cámara y transición:** macro fija en el contacto con deriva lenta, sacudida de 6 cuadros cuando el vidrio apoya y giro de 20° para mostrar la lámina de canto. Pasa cuando la lámina se retira.
- **Texto en pantalla:** `AGUA EN LOS SURCOS` → `AIRE ATRAPADO` → `COPIA PLANA`

### Escena 6 · Cierre · 47–51,9 s (cuadros 1411–1558)
- **Se ve:** vuelve el dedo entero, las capas se juntan y el corte se cierra. Un anillo `#00E5FF` bajo la yema confirma la lectura. Los últimos 20 cuadros, el teléfono queda entero y quieto.
- **Cámara y transición:** retroceso lento hasta el encuadre del cuadro 0. De ahí, el plano de corte barre hacia el final con las cuentas.
- **Texto en pantalla:** `¿PANTALLA, BOTÓN O CARA?`

## 3. Prompt para Blender 3D
```text
ESCENA Y RENDER
Blender 4.2 o superior, Cycles, 1080×1920, 30 fps, cuadros 0–1558. 1 unidad = 1 mm.
Color Management: View Transform "Standard", Look None, Exposure 0, Gamma 1. Mundo de color plano #0B1117, fuerza 1.
Estilo: clean cutaway industrial, superficies mate, sin texturas de suciedad, fondo vacío.
Fuera de escala a propósito: grosor de las capas y relieve de la huella (en la realidad, décimas y centésimas de milímetro).

PATRÓN DE HUELLA (una sola fórmula para el dedo, la foto y la malla)
d = raíz(x² + (0.7·(y+1))²) + 0.35·sen(0.5x + 0.6y)
h(x,y) = 0.5 + 0.5·cos(2π·d / 1.6)     → 1 = cresta, 0 = surco

GEOMETRÍA PRINCIPAL (z = 0 es la cara superior del vidrio; estado "separado")
- DEDO: tubo elíptico de semiejes 8 (x) y 6.8 (z), centro en z = 4.9, punta redondeada en y = -9.5, largo hasta y = 42. Desde y = 2 el centro sube 0.012·(y-2)². Base aplastada contra z = 0; en la zona de contacto, cada punto sube 0.9·(1-h): así quedan los surcos. Malla densa: 260×720.
- VIDRIO: x ±11, y -24 a 18, z -1.6 a 0, esquinas de radio 3.
- PANEL_OLED: x ±10.4, y -23.4 a 17.4, z -7 a -6. PIXELES: matriz 20×41 de cubos de 0.6×0.6×0.06 cada 1 unidad sobre su cara superior.
- SENSOR: placa x ±7, y -9.5 a 8, z -15.4 a -14.8.
- CARCASA: bandeja x ±12, y -25 a 19, z -20 a -16.5, vaciada con HUECO (x ±10.6, hasta y = 17.6, piso en z = -18.6).
- LENTE: esfera de radio 2.6 aplastada a 0.55 en z, en (0, -3, -13.4). Solo en el modo óptico.
- RAYO_0…5 (radio 0.09), con x = -5, -3, -1, 1, 3, 5: (1.35x, -2.5, -6) → (x, -0.1, 0) → (0.25x, -3, -12.2) → (-0.35x, -3, -14.8).
- FOTO_2D: rejilla x ±6.4, y -9 a 7.4, en z = -14.7; conservar solo las caras con h > 0.5.
- MAPA_HUELLA: rejilla 90×90, mismas medidas, z = -14.5 + relieve·h. Modificador Wireframe de 0.045. "relieve" es un valor animable: 0 = plano, 1.1 = lectura correcta, 0.15 = lectura fallida.
- FRENTE_0…2: láminas de 12.8×16.4×0.1 que suben del SENSOR al DEDO.
- ECO_SURCO_0…6: cilindros de radio 0.17 en y = -0.25, de z = -14 a 0.35, en x = -4.24, -2.65, -0.56, 0.28, 1.99, 3.59, 5.4.
- ECO_CRESTA_0…6: radio 0.08, de z = -14 a 0, en x = -4.97, -3.48, -1.73, -0.13, 1.21, 2.77, 4.47.
- AGUA: placa redondeada x ±7.6, y 0.04 a 9, z 0 a 0.88.
- VIDRIO_TEMPLADO: x ±9, y -24 a 16, z 0.5 a 2.18. PEGAMENTO: dos tiras, de x = ±4.6 a ±9, z 0 a 0.5. AIRE: x ±4.5, y 0.03 a 9, z 0.02 a 0.48. Cuando apoya, el DEDO sube 2.2.
- COPIA: lámina de 16×18×0.1 con el patrón h impreso, sin relieve.

CORTE
Un cubo por pieza (CORTE_DEDO, CORTE_VIDRIO, CORTE_PANEL, CORTE_CARCASA, CORTE_TEMPLADO), Boolean Difference, Solver Exact, Materials: Transfer, material CORTE #E6EDF3.
Cada cubo quita todo lo que está por delante de: y = 0 en DEDO, -0.01 en VIDRIO y VIDRIO_TEMPLADO, -4.5 en PANEL_OLED y PIXELES, -13 en CARCASA. El SENSOR queda entero. Así las capas se leen escalonadas.
Estado "cerrado": cubos en y = -30 y capas pegadas, sumando en z: PANEL_OLED y PIXELES +4.4, SENSOR +12.2, CARCASA y HUECO +14.9.

MATERIALES (Principled BSDF)
- TITANIO #2A3441: metallic 0.3, roughness 0.5 → DEDO y CARCASA. El dedo es un maniquí: sin piel, uña ni poros.
- CORTE #E6EDF3: metallic 0, roughness 0.6.
- VIDRIO #8C98A6: roughness 0.08, alpha 0.45 → VIDRIO, VIDRIO_TEMPLADO, LENTE.
- PANEL #141B24: metallic 0.2, roughness 0.35. PIXELES #5A6878; encendidos, SEÑAL.
- ACERO #8C98A6: metallic 0.9, roughness 0.35 → SENSOR.
- SEÑAL #00E5FF: base negra, emisión 1.0, specular 0 → RAYO, FOTO_2D, MAPA_HUELLA, ECO_SURCO. ECO_CRESTA con emisión 0.25. FRENTE con alpha 0.12.
- FALLA #FF5722: igual que SEÑAL. Mezclar SEÑAL→FALLA con un valor animable "falla" de 0 a 1. AIRE usa FALLA con alpha 0.8.
- AGUA #8C98A6: emisión 0.9, alpha 0.75.

ILUMINACIÓN (Area, todas apuntando a (0, 3, -4))
- CLAVE (-6, -60, 38), 52000 W, tamaño 24, blanca: pega de frente en la cara cortada.
- RELLENO (55, -25, 5), 9000 W, tamaño 22, #EBF6FF.
- CONTORNO_DER (35, 40, 30), 22000 W, tamaño 14, #DAF6FF.
- CONTORNO_IZQ (-45, 15, 10), 22000 W, tamaño 16, #DAF6FF.

CÁMARA
Perspectiva, 90 mm, sensor vertical de 36 mm, 45° de giro, 35° de elevación, sin rotación sobre su eje (el conjunto ya es vertical).
- BASE: mira a (3, 2.5, -8) desde 190 → posición (113, -107.6, 101).
- CERRADO: mira a (1, -3, -1) desde 220.
- MACRO: mira a (0, 0, -3.5) desde 75.
- RASANTE: mira a (0, -2, -12) desde 75, elevación 14°.

CUADRO DE REFERENCIA (imagen fija): cámara BASE, capas separadas y cortadas, ECO_SURCO y ECO_CRESTA visibles, MAPA_HUELLA con relieve 1.1, todo en SEÑAL.

ANIMACIÓN CLAVE (cuadros medidos sobre la narración)
- 0–94: cámara de CERRADO a BASE (0–64) y avance hacia MACRO. Los cubos de corte entran en 12–40 con 4 cuadros de diferencia; las capas se separan en 30–60; FRENTE sale en 75.
- 94–345: se iluminan VIDRIO (106), PANEL_OLED (136) y SENSOR (236). LENTE visible en 290–314; FRENTE en 319.
- 345–635: PIXELES encendidos en 381; RAYO sube en 394–428, baja en 436–471 y cruza la LENTE en 497–520. FOTO_2D aparece en 551 y la LENTE se va; cámara a RASANTE en 575–612.
- 635–1037: FRENTE sube en 702–775 (cámara a MACRO). ECO_CRESTA baja en 798–840, ECO_SURCO en 856–940. FOTO_2D se funde en MAPA_HUELLA y "relieve" pasa de 0 a 1.1 en 976–1026; cámara a BASE.
- 1037–1195: cámara MACRO. AGUA entra en 1060–1100; "falla" de 0 a 1 y "relieve" de 1.1 a 0.15 en 1119–1158. En 1161–1195 se retira el AGUA y los dos valores vuelven.
- 1197–1310: DEDO sube, VIDRIO_TEMPLADO baja en 1202–1240, AIRE se enciende en 1246; "falla" a 1 y "relieve" a 0.15 en 1262–1300.
- 1310–1411: salen VIDRIO_TEMPLADO y DEDO; "falla" a 0; vuelven LENTE y FOTO_2D; COPIA apoya en 1358 y FOTO_2D pasa a FALLA en 1391.
- 1411–1558: vuelve el DEDO, capas y cubos a "cerrado" en 1430–1500, anillo SEÑAL bajo la yema en 1515, cámara a CERRADO. Quieto de 1538 a 1558.

POSTPROCESO
Glare tipo Bloom, umbral 0.9, mezcla baja, solo sobre SEÑAL y FALLA. Entregar un clip por escena para montar textos y subtítulos en Remotion.

EVITAR
Vista AgX o Filmic (apagan la paleta), cámara ortográfica, logos o modelos reconocibles, piel realista, íconos de candado, ondas dibujadas como señal wifi, naranja antes del cuadro 1119.
```

## 4. SEO de publicación
- **Títulos:**
  1. Hay teléfonos que escuchan tu huella
  2. ¿Cómo lee tu huella la pantalla del celular?
  3. Por qué tu huella falla con el dedo mojado
- **Descripción:**
  Debajo de tu pantalla hay un sensor que mira tu huella o la escucha con ultrasonido.
  Así funciona por dentro el lector de huellas del celular o móvil, óptico y ultrasónico, y por qué falla con agua o con un vidrio templado mal pegado.
- **Hashtags:** #CorteTecnico #Ingenieria #LectorDeHuellas #Ultrasonido #Smartphone

**Respaldo** (✔ = leído en la página original; ○ = consultado solo por búsqueda):
- ✔ Gancho: Qualcomm dice que su sensor, «en lugar de los escaneos fotográficos tradicionales», manda un pulso ultrasónico contra el dedo y lee crestas y surcos; el resultado es un mapa 3D ([Qualcomm, 2024](https://www.qualcomm.com/news/onq/2024/12/the-magic-touch-why-more-smartphones-are-adopting-ultrasonic-fingerprint-sensors) y [ficha del sensor](https://www.qualcomm.com/products/features/fingerprint-sensors), con 0,2 mm de espesor). Es el fabricante: no apareció una comparación independiente.
- ✔ Óptico: la luz del panel ilumina el dedo, crestas y surcos la reflejan distinto, y una lente forma una imagen 2D ([patente US 10,318,791](https://patents.google.com/patent/US10318791B2/en)). ○ En OLED alumbran los propios píxeles y el reflejo pasa por los huecos del panel ([US 10,410,037](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10410037)). Algunos modelos usan microlentes o colimadores en lugar de una lente.
- «La cresta absorbe una parte; el surco lo devuelve casi entero»: cálculo propio con impedancias acústicas de manual (vidrio 13, piel 1,6, agua 1,48 y aire 0,0004 MRayl). En la cara del vidrio vuelve ≈ 61 % de la energía con piel, ≈ 63 % con agua y ≈ 100 % con aire. Por eso el agua borra la diferencia. Simplifica: un teléfono suma capas y recubrimientos.
- ✔ Agua: la cresta casi no cambia, pero el surco lleno de agua devuelve mucha menos energía; la diferencia queda «demasiado chica» y la huella puede no reconocerse ([patente US 11,482,038](https://patents.google.com/patent/US11482038B2/en)). ○ Lo mismo en una [tesis de la Universidad de Windsor](https://uwindsor.scholaris.ca/server/api/core/bitstreams/d4f9da6a-9a04-4133-80d3-9a518a5c4b39/content) (la página tiene un control antibots).
- **Matiz que van a comentar:** ✔ Qualcomm y [Android Central](https://www.androidcentral.com/phones/why-ultrasonic-fingerprint-sensors-just-dont-work-for-me) dicen que el ultrasónico lee dedos mojados. Por eso el guion dice «empapa» y «llena los surcos», no «húmedo».
- ✔ Vidrio templado: el adhesivo solo en los bordes deja un hueco de aire que «causa grandes problemas»; el adhesivo completo ayuda, aunque no siempre alcanza, y el óptico no sufre este problema (Android Central, experiencia de un periodista). [Samsung](https://www.samsung.com/us/support/troubleshoot/TSG10010526/) recomienda un protector compatible y usar «Improve accuracy». ○ El grosor como causa aparece en blogs de vendedores, con límites que no coinciden: el guion no da cifra.
- Copia plana: ✔ Qualcomm afirma que ni una fotografía ni un molde engañan a su sensor y que los ópticos quedan más expuestos. ○ Hay patentes dedicadas a que el óptico rechace copias en dos dimensiones ([US 11,093,595](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11093595)). No apareció un ensayo que compare los dos: el guion dice «más fácil», no «fácil».
- ○ **El ultrasónico no es infalible**, diga lo que diga el fabricante: en 2019 alguien desbloqueó un Galaxy S10 con una huella impresa en 3D ([9to5Google](https://9to5google.com/2019/04/08/galaxy-s10-fingerprint-sensor-3d-print/)). No prometerlo en los comentarios.
- El prompt de Blender se probó en Blender 5.3: la escena se construye con estas medidas y se renderizaron imágenes fijas de los estados cerrado, base, óptico, agua y vidrio templado. La animación completa no se renderizó.
