# Ep. 02 · Peine láser capilar

## 1. Guion de locución
```text
Este peine tiene láseres de verdad entre las púas.

Al abrirlo aparece una fila de diodos láser. Cada uno emite luz roja, de unos seiscientos cincuenta nanómetros. Es tan débil que no calienta la piel.

Pero el cabello bloquea buena parte de esa luz. Para eso están las púas. Separan el cabello y abren un camino directo hasta el cuero cabelludo.

¿Y qué hace la luz ahí abajo? La hipótesis más aceptada es que las mitocondrias del folículo la absorben. Así producirían más energía y alargarían la fase de crecimiento.

¿Dónde está el límite? En un folículo ya cerrado, la luz no tiene nada que activar. Tampoco sirve un equipo con luces rojas de adorno, sin la potencia ni la longitud de onda correctas. Y los ensayos duran apenas seis meses.

Después de verlo por dentro, ¿lo probarías tú o te parece puro marketing?
```
144 palabras · 47 s de voz, medidos en la toma final de Tony

[`voz/locucion.mp3`](voz/locucion.mp3) es la locución y [`voz/tiempos.json`](voz/tiempos.json) tiene el segundo en que empieza y termina cada palabra: sirve para los subtítulos y es lo que mueve la escena.

## 2. Escenas
Tiempos reales de la voz, a 30 cuadros por segundo. Después van los 4,5 s del final con las cuentas: 52 s en total.

### Escena 1 · Gancho · 0–2,5 s (cuadros 0–76)
- **Se ve:** el peine cerrado, titanio `#2A3441`, en diagonal. En «láseres» se encienden en fila los haces entre las púas, cian `#00E5FF` con núcleo rojo.
- **Cámara y transición:** arranca en movimiento y se acerca a las púas, casi de frente para que ninguna tape un haz.
- **Texto en pantalla:** `LÁSER DE VERDAD`

### Escena 2 · Mecanismo 1 · 2,5–10,5 s (cuadros 76–316)
- **Se ve:** en «Al abrirlo» la carcasa frontal se separa y sube; queda el corte en blanco humo `#E6EDF3` con placa, batería y nueve diodos. En «emite luz» los haces se prenden uno a uno y tocan la piel.
- **Cámara y transición:** entra por el corte hasta el macro de los diodos y baja con la luz hasta la piel.
- **Texto en pantalla:** `DIODOS LÁSER` → `650 nm` → `LUZ FRÍA`

### Escena 3 · Mecanismo 2 · 10,5–18,4 s (cuadros 316–553)
- **Se ve:** el cabello cruza los haces y los apaga a la mitad. Las púas se iluminan al nombrarlas; en «Separan» abren el cabello, la luz vuelve a pleno y en «cuero cabelludo» entra en la piel.
- **Cámara y transición:** macro entre dos púas y desplazamiento lateral hasta el folículo activo.
- **Texto en pantalla:** `PÚAS GUÍA` → `CAMINO LIBRE`

### Escena 4 · Mecanismo 3 · 18,4–29,1 s (cuadros 553–873)
- **Se ve:** el bulbo en corte. Las mitocondrias se marcan al nombrarlas y se encienden en «absorben»; en «energía» suben las partículas de ATP y en «crecimiento» el cabello engrosa y se alarga.
- **Cámara y transición:** desciende por el haz hasta el bulbo, lo rodea y sube siguiendo el cabello.
- **Texto en pantalla:** `MITOCONDRIAS` → `HIPÓTESIS: +ATP`

### Escena 5 · Punto de falla · 29,1–42,5 s (cuadros 873–1274)
- **Se ve:** corte seco. El folículo cerrado se tiñe de `#FF5722` en «cerrado» y el haz rebota. En «luces rojas» se enciende un led de adorno con un cono difuso que muere en la superficie, al lado del láser que sí llega al bulbo.
- **Cámara y transición:** rodea el folículo cerrado y retrocede hasta ver los tres casos juntos.
- **Texto en pantalla:** `FOLÍCULO CERRADO` → `LED DE ADORNO ≠ LÁSER` → `ENSAYOS: 6 MESES`

### Escena 6 · Cierre · 42,5–47,7 s (cuadros 1274–1432)
- **Se ve:** la piel se retira, la carcasa baja y cierra en «puro marketing». El peine queda entero y quieto.
- **Cámara y transición:** retroceso hasta la vista isométrica completa.
- **Texto en pantalla:** `¿LO PROBARÍAS?`

## 3. Prompt para Blender 3D
Es el prompt original. Las marcas de tiempo y las ondas de microcorriente quedaron reemplazadas por las escenas de arriba.

```text
Actúa como artista técnico senior de Blender (Python/bpy) y director de motion graphics industriales.

Crea la escena base 3D vertical (1080x1920, 30 fps, motor EEVEE Next con AgX High Contrast o Cycles optimizado) para el Episodio 1 de «Corte Técnico» (@cortetecnico): corte transversal limpio de un peine láser capilar LLLT.

1. ENTORNO E ILUMINACIÓN:
- Fondo de estudio industrial limpio: gradiente radial sutil centrado en `#0B1117` (sin horizonte marcado).
- Iluminación de 3 puntos: luz principal fría suave (key), luz de contorno (rim) en cian `#00E5FF` para perfilar biseles de titanio, y luz de relleno mínima para mantener alto contraste de silueta.
- Profundidad de campo (DoF) sutil enfocada en el plano de corte.

2. GEOMETRÍA DEL PEINE (CLEAN CUTAWAY):
- Carcasa exterior ergonómica dividida longitudinalmente al 50%: mitad trasera sólida en material Principled BSDF gris titanio mate `#2A3441` (Metallic 0.75, Roughness 0.35, biselado limpio); mitad frontal animable para deslizarse en eje X/Y y descubrir el interior.
- Interior expuesto:
  * **Batería interna:** cilindro/celda prismática minimalista con etiqueta técnica limpia y conectores metálicos.
  * **Placa PCB:** geometría delgada en tono oscuro `#142029` con pistas geométricas emisivas en `#00E5FF`, microcontrolador central y resistencias SMD estilizadas.
  * **Matriz de diodos láser:** 7 a 9 cápsulas metálicas alineadas emitiendo haces cilíndricos muy finos y coherentes (núcleo rojo tenue para representar 650 nm rodeado de aura técnica `#00E5FF` al activar vista de energía).
  * **Púas guía / difusoras:** peines cilíndricos translúcidos con puntas redondeadas (Transmission 0.85, IOR 1.49) ubicados a ambos lados de los diodos para simular la separación del cabello.

3. SECCIÓN SIMPLIFICADA DEL CUERO CABELLUDO Y FOLÍCULO:
- Bloque rectangular biselado colocado debajo del peine en corte transversal limpio:
  * Capa superior (epidermis) semitranslúcida en gris azulado muy sutil (no piel hiperrealista ni sangre).
  * Dos folículos capilares estilizados en geometría limpia:
    - **Folículo A (activo/debilitado):** con bulbo, red vascular estilizada en `#00E5FF` y partículas emisivas simulando producción de ATP al impactar el haz.
    - **Folículo B (cerrado/inactivo · escena de falla):** capa superior sellada y material virado a `#FF5722` donde los haces se bloquean/rebotan.
  * Filamentos de cabello minimalistas separados por las púas del peine.

4. CÁMARA Y RENDER PARA REMOTION:
- Curvas Bézier suaves sin interpolación lineal brusca: plano isométrico inicial → dolly-in macro a los diodos y púas → descenso al bulbo del folículo → giro lateral a comparativa de LED falso (cono difuso en `#FF5722`) vs. láser coherente → pull-back final.
- Exporta cada bloque sincronizado a las marcas de tiempo (0–4 s, 4–15 s, 15–26 s, 26–36 s, 36–50 s, 50–56 s) listo para componer en Remotion con tipografía Inter / Space Grotesk (`#E6EDF3`), SafeZones y logo `@cortetecnico`.
```

### Escena construida
[`blender/escena_base.py`](blender/escena_base.py) arma la escena, la anima sobre la voz y la renderiza. Necesita Blender 5.x o `pip install bpy` (Python 3.13). Si se regraba la locución, alcanza con reemplazar los dos archivos de `voz/`.

```
python3 blender/escena_base.py --blend out/peine-laser.blend                 # abrir en Blender
python3 blender/escena_base.py --bloque 1 2 3 4 5 6 --unir --salida out      # seis MP4 finales y el video con la voz
python3 blender/escena_base.py --bloque 2 --escala 40 --muestras 4 --paso 2  # borrador rápido
```

![Los seis bloques](escena-base.jpg)

Donde el prompt y las reglas del canal no coincidían, mandaron las reglas:
- **Vista `Standard`, no AgX High Contrast:** AgX lava el cian y el naranja y dejan de ser los hex de la paleta.
- **Naranja `#FF5722` solo desde el bloque 5.** El núcleo de 650 nm va en un rojo propio, `#FF2B20`, para no confundirlo con la falla.
- **Cara cortada en blanco humo `#E6EDF3`:** carcasa, bandeja, epidermis y vaina del folículo.
- **Cámara en perspectiva de 90 mm** en ángulo isométrico; con una ortográfica, el *dolly-in* no se vería.
- **Cycles, no EEVEE:** EEVEE necesita placa de video y no se pudo probar.

Fuera de escala: la piel, los folículos, las mitocondrias y el grosor de los haces están ampliados.

## 4. SEO de publicación
#### 3 opciones de título corto (alto gancho)
1. `Por dentro del PEINE LÁSER capilar: ¿ciencia o marketing? 🔬`
2. `Así funciona un peine de 650 nm por dentro (y cuándo NO sirve)`
3. `Diodos láser vs. LEDs falsos: la verdad del peine capilar ⚙️`

#### Descripción (2 líneas)
Abrimos en corte 3D un peine láser capilar LLLT para ver sus diodos de 650 nm, sus púas ópticas y lo que realmente ocurre en el folículo (incluyendo sus límites reales).
¿Ya probaste uno o crees que es puro marketing? Te leemos en los comentarios.

#### 5 hashtags
`#CorteTecnico #Ingenieria3D #ComoFunciona #Tecnologia #LLLT`

## Respaldo
Las fuentes se consultaron por buscador: la red del entorno bloquea las páginas originales. **Conviene abrirlas antes de publicar.**

- **«Seiscientos cincuenta nanómetros»:** el HairMax LaserComb emite a 655 nm y es Clase 3R ([ensayo de 2009](https://pubmed.ncbi.nlm.nih.gov/19366270/), [FDA K142573](https://fda.innolitics.com/device/K142573)).
- **«El cabello bloquea buena parte de esa luz»:** 2 mm de cabello ya la reducen un 32–37 % ([ISHRS](https://ishrs.org/red-light-therapy-hair-loss/)).
- **«La hipótesis más aceptada» (mitocondrias y energía):** el mecanismo «no se conoce del todo», aunque hay varias teorías ([PMC8906269](https://pmc.ncbi.nlm.nih.gov/articles/PMC8906269/)).
- **«Los ensayos duran apenas seis meses»:** 26 semanas, con entre 18 y 26 cabellos más por cm² contra 2 a 9 del aparato simulado. El estudio lo financió en parte el fabricante ([Jimenez, 2014](https://link.springer.com/article/10.1007/s40257-013-0060-6)).
- **«Luces rojas de adorno»:** la frase apunta a luces sin potencia ni longitud de onda adecuadas, no a cualquier led. Un ensayo de 2025 con gorras solo de ledes encontró más densidad que el aparato simulado, aunque solo al sumar sus tres versiones ([PubMed 39679573](https://pubmed.ncbi.nlm.nih.gov/39679573/)).
- **Sin fuente textual: «no calienta la piel».** Es coherente con la baja potencia, y una revisión habla de dosis demasiado bajas para un efecto térmico ([PMC3944668](https://pmc.ncbi.nlm.nih.gov/articles/PMC3944668)), pero nadie lo dice con esas palabras.
- **Sin fuente textual: «en un folículo ya cerrado, la luz no tiene nada que activar».** Los ensayos se hicieron en personas con caída en curso, no sobre zonas sin folículos. Es una inferencia razonable, no un dato medido.
- Si en los comentarios aparece «aprobado por la FDA»: estos equipos pasan por la vía 510(k), están autorizados (*cleared*), no aprobados.
