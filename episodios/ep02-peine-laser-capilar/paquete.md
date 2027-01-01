# Ep. 02 · Peine láser capilar

El paquete original venía como Ep. 01, pero ese número ya es de los cables submarinos.

## 1. Guion de locución
```text
No es magia ni un peine con luces de adorno: así funciona por dentro el peine láser que promete estimular el pelo.

Al abrir la carcasa, la pieza clave son sus diodos láser de baja potencia, calibrados alrededor de seiscientos cincuenta nanómetros y pocos milivatios. Es luz fría que atraviesa la superficie de la piel sin quemar.

Segundo paso: las púas ópticas separan el cabello para que el haz llegue directo al cuero cabelludo, mientras la microcorriente o vibración apoya el flujo sanguíneo local. Allí, las mitocondrias del folículo absorben esa luz y producen más energía celular, llamada a te pe, para alargar la fase de crecimiento.

¿Dónde está el límite? Si el folículo ya está cerrado o el equipo usa ledes baratos sin potencia ni longitud de onda real, no hace absolutamente nada.

¿Ya probaste uno o te parece puro marketing? Déjalo en los comentarios y sigue a Corte Técnico.
```
151 palabras · ≈ 49 s de voz a 3,07 palabras/s (Tony)

**Sin cerrar:** el revisor marca 3 errores (5 párrafos en vez de 6, gancho de 22 palabras y un cierre que no termina en pregunta). El texto es el original; la versión corregida está en [`guion-propuesto.md`](guion-propuesto.md), a la espera de aprobación.

## 2. Escenas
- **Identidad visual fija:** fondo `#0B1117`, carcasa gris titanio `#2A3441`, tipografía **Inter / Space Grotesk** en blanco humo `#E6EDF3`, energía/señales/microcorriente en cian eléctrico `#00E5FF` (con un destello fino rojo-anaranjado solo en el núcleo del haz para representar físicamente la longitud de onda de `650 nm`), y alerta/punto de falla en naranja industrial `#FF5722`.
- **Subtítulos y marca:** banda limpia palabra por palabra en zona segura inferior y logotipo `@cortetecnico` discreto arriba a la izquierda durante todo el video.

| Tiempo | Bloque | Acción visual y cámara (Blender 3D / Remotion) | Etiquetas en pantalla |
| :--- | :--- | :--- | :--- |
| **0:00 – 0:04** | **Gancho** | Peine láser en perspectiva isométrica sobre `#0B1117`. La mitad superior de la carcasa `#2A3441` se desliza hacia arriba (*exploded cutaway*) revelando placa PCB, batería y diodos en un solo movimiento seco. Cámara hace *dolly-in* rápido. | `NO ES UN PEINE CON LUCES` |
| **0:04 – 0:15** | **Mecanismo · Paso 1 (Diodos)** | Zoom macro a la hilera de diodos láser de baja potencia (`~5 mW`). Se encienden haces coherentes en cian `#00E5FF` con núcleo rojo tenue que penetran una sección translúcida de epidermis sin generar calor. | `DIODOS LÁSER · 650 nm` / `Luz fría · Sin quemar` |
| **0:15 – 0:26** | **Mecanismo · Paso 2 (Púas guía + flujo)** | Paneo lateral siguiendo las **púas difusoras/separadoras** que abren dos grupos de cabellos geométricos para despejar el paso de la luz. Ondas cian de microcorriente/vibración recorren los capilares bajo la piel. | `PÚAS GUÍA` / `Flujo sanguíneo ↑` |
| **0:26 – 0:36** | **Mecanismo · Paso 3 (ATP celular)** | *Cutaway* macro del bulbo capilar debilitado. Al recibir los fotones, brillan partículas cian dentro de las mitocondrias de la raíz representando aumento de **ATP** y extensión de la fase anágena. | `FOTOBIOMODULACIÓN` / `+ATP celular` |
| **0:36 – 0:50** | **Punto de falla / Límite real** | Transición rápida con acento naranja `#FF5722`. Pantalla dividida en el mismo bloque 3D: **(A)** folículo completamente cerrado/fibrosado donde la luz rebota sin respuesta (`Folículo inactivo`), y **(B)** un LED genérico barato emitiendo un cono ancho y difuso que no alcanza la raíz (`LED decorativo ≠ láser`). | `LÍMITE REAL` / `Sin constancia o folículo cerrado = 0 efecto` |
| **0:50 – 0:56** | **Cierre interactivo** | *Pull-back* a la vista isométrica completa del peine con su contorno técnico limpiándose. Pregunta de debate centrada en `#E6EDF3` y placa breve de **Corte Técnico** (`@cortetecnico`). | `¿SIRVE O ES MARKETING?` |

**Marcas con la voz real.** Las de la tabla son las del paquete y suman 56 s. Leído por Tony, el guion cae en otros tiempos; la escena se resincroniza con `--marcas voz`:

| Bloque | Tabla | Con la voz |
|---|---|---|
| 1 Gancho | 0–4 s | 0–7,2 s |
| 2 Diodos | 4–15 s | 7,2–18,6 s |
| 3 Púas y flujo | 15–26 s | 18,6–27,4 s |
| 4 ATP | 26–36 s | 27,4–34,9 s |
| 5 Límite | 36–50 s | 34,9–43,6 s |
| 6 Cierre | 50–56 s | 43,6–49,2 s |

Los bloques 3 y 4 salen del mismo párrafo; el corte en 27,4 s es una estimación.

## 3. Prompt para Blender 3D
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
[`blender/escena_base.py`](blender/escena_base.py) arma todo lo anterior, lo anima y lo renderiza. Necesita Blender 5.x o `pip install bpy` (Python 3.13).

```
python3 blender/escena_base.py --blend out/peine-laser.blend          # abrir en Blender
python3 blender/escena_base.py --bloque 1 2 3 4 5 6 --salida out      # seis MP4 finales
python3 blender/escena_base.py --bloque 2 --escala 40 --muestras 4 --paso 2   # borrador rápido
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
Las cuatro fuentes del paquete no se pudieron abrir (la red del entorno las bloquea): esto se contrastó por buscador. **Conviene abrirlas antes de publicar.**

- **Longitud de onda y clase:** el HairMax LaserComb emite a 655 nm y es Clase 3R ([ensayo de 2009](https://pubmed.ncbi.nlm.nih.gov/19366270/), [FDA K142573](https://fda.innolitics.com/device/K142573)).
- **«Pocos milivatios»:** la potencia por haz de ese peine no apareció. Otro equipo declara menos de 5 mW por diodo ([K242620](https://510k.innolitics.com/device/K242620)). El paquete cita «haces de <5 mm» en PMC3986893: puede ser una errata de «<5 mW».
- **Eficacia:** a 26 semanas, entre 18 y 26 cabellos más por cm² con el peine, contra 2 a 9 con el aparato simulado. El estudio lo financió en parte el fabricante ([Jimenez, 2014](https://link.springer.com/article/10.1007/s40257-013-0060-6)).
- **Mitocondrias y ATP:** es la hipótesis principal, no un hecho cerrado: el mecanismo «no se conoce del todo» ([PMC8906269](https://pmc.ncbi.nlm.nih.gov/articles/PMC8906269/)).
- **Púas que despejan el camino:** 2 mm de cabello ya reducen la luz un 32–37 % ([ISHRS](https://ishrs.org/red-light-therapy-hair-loss/)).
- **Sin respaldo: «la microcorriente o vibración apoya el flujo sanguíneo local».** Ninguna fuente encontrada lo sostiene para estos peines.
- **Discutible: «no hace absolutamente nada»**, dicho de los ledes. Un ensayo de 2025 con gorras solo de ledes encontró más densidad que el aparato simulado, aunque solo al sumar sus tres versiones ([PubMed 39679573](https://pubmed.ncbi.nlm.nih.gov/39679573/)). La frase vale para luces de adorno, no para cualquier led.
- **«Aprobados por la FDA»:** estos equipos pasan por la vía 510(k): están autorizados (*cleared*), no aprobados.
