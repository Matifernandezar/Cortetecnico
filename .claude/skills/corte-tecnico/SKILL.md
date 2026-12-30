---
name: corte-tecnico
description: Genera el paquete completo de un episodio de «Corte Técnico» (@cortetecnico), el canal vertical 9:16 de ingeniería invisible explicada en cortes 3D - guion de locución de 48–58 s para ElevenLabs, escenas por marcas de tiempo, prompt técnico de Blender 3D y SEO, en español neutro con tuteo. Usar siempre que el usuario nombre Corte Técnico, pida un episodio o le pase un tema suelto de máquinas, infraestructura o tecnología («cables submarinos», «freno de ascensor», «microondas», «airbag», «cómo funciona un transformador por dentro»), aunque no pida explícitamente un guion. No usar para temas de salud o nutrición ni para videos de otros canales.
---

# Corte Técnico: paquete de producción de un episodio

El canal muestra lo que hay adentro de los objetos que todos usan y nadie ve. Cada episodio tiene **un objeto, un mecanismo y una falla**. Si el tema es muy amplio («internet», «aviones»), elegí la pieza más visual («el cable submarino», «el tren de aterrizaje») y decilo en una línea; no preguntes.

Al usuario se le habla en rioplatense. **Todo lo que va al video y a la publicación sale en español neutro con tuteo** (EE. UU., España y Latinoamérica).

## Flujo
1. **Verificar los datos.** Buscá cada cifra y cada paso del mecanismo antes de escribir (fabricantes, normas, organismos, universidades). A un canal de ingeniería lo corrigen en los comentarios: un número sin fuente se reemplaza por una descripción («miles de voltios») o se saca.
2. **Escribir el guion** con la estructura de abajo.
3. **Pasar el revisor** y corregir hasta que no queden errores: `python3 <carpeta de esta skill>/scripts/revisar_guion.py <archivo.md> [--ritmo 3.07]`. Cuenta palabras, estima la duración y devuelve las marcas de tiempo reales de cada escena. Usá esas marcas en el desglose; no las inventes. Si no podés ejecutarlo, contá a mano: segundos = palabras ÷ 3,07.
4. **Entregar los 4 entregables** en el orden y con los títulos del final. Leé `ejemplos/ep01-cables-submarinos.md` si es el primer episodio de la sesión: es la vara de calidad y de formato, y `ejemplos/ep01-escena-base.jpg` muestra cómo se ve su prompt de Blender ya renderizado.

## Guion: 6 párrafos, 4 bloques
**Total: 135–160 palabras (apuntá a 140–155).** La voz del canal, Tony, lee a 3,07 palabras/s (medido en tres narraciones): son 44–52 s de voz. Después de la pregunta va el **final con las cuentas del canal** (4,5 s, igual en todos los episodios): no se escribe ni se narra, y ya está descontado en este total. Si algún día cambia la voz, medí su ritmo (palabras ÷ segundos) y recalculá: lo que manda es durar 48–58 s.

| Párrafo | Bloque | Tiempo guía | Palabras | Qué hace |
|---|---|---|---|---|
| 1 | **Gancho** | 0–3 s | 8–10 ideal, nunca 15 o más | Contraste físico o dato sorprendente. La cámara ya está entrando al objeto. |
| 2 | **Mecanismo · paso 1** | 3–12 s | 24–31 | Qué pasa primero. |
| 3 | **Mecanismo · paso 2** | 12–22 s | 24–31 | Qué lo controla. |
| 4 | **Mecanismo · paso 3** | 22–31 s | 24–31 | Qué lo transmite o lo frena. |
| 5 | **Punto de falla** | 31–44 s | 33–41 | Qué pasa cuando esa pieza falla o qué la amenaza, y qué lo evita o lo arregla. |
| 6 | **Cierre** | 44–49 s | 12–17 | Una sola pregunta, directa y fácil de contestar. |
| — | **Final** | 4,5 s | 0 | El emblema del canal se abre en corte y enciende las cuatro cuentas. No va en el guion ni en las escenas. |

- **Gancho:** en tres segundos entran unas nueve palabras. Escribí tres, quedate con el más físico y verdadero. Sirve lo que se puede *ver*: tamaño contra tarea («Este cable del grosor de una manguera mueve internet»), fuerza contra fragilidad, o una creencia al revés. Nada de «¿Sabías que…?».
- **Mecanismo:** cada paso responde la pregunta que dejó abierta el anterior («Pero la luz se debilita. Por eso…»). Eso sostiene la retención más que cualquier dato suelto. Una pieza nueva por paso, nombrada justo cuando se enciende en pantalla.
- **Falla:** es el pico de tensión. Contala como mecánica («el resorte pierde tensión y la zapata muerde el riel»), no como tragedia.
- **Cierre:** pregunta de experiencia o de elección («¿Subirías?», «¿Qué dejaría de funcionar primero en tu casa?»). Sin «suscríbete» ni despedidas: seguir al canal lo pide el final en pantalla.

### Reglas de locución (ElevenLabs)
- Números, porcentajes y unidades **en letras**: «noventa y nueve por ciento», «setenta kilómetros». Siglas y fórmulas, desarrolladas: «dióxido de carbono», no «CO₂».
- Frases de 18 palabras o menos, una idea por frase. Las pausas se marcan con puntuación, no con etiquetas: el texto se pega tal cual.
- Sin saludos, sin «en este video», sin adjetivos de relleno («increíble», «impresionante»).
- Los grandes números, en «mil millones», nunca «billón» (en EE. UU. se entiende otra cifra).

**Vocabulario que se entiende en los tres mercados**

| Evitar | Usar |
|---|---|
| celular / móvil | teléfono |
| computadora / ordenador | equipo, pantalla |
| carro / coche | auto, vehículo |
| heladera / nevera | refrigerador |
| caño / cañería | tubo, tubería |
| enchufe / tomacorriente | toma de corriente |
| acá / allá, recién, plata | aquí / allí, apenas, dinero |
| coger, vosotros, vos | tomar, ustedes, tú |

«Ascensor» y «elevador», o «airbag» y «bolsa de aire»: una en la voz, la otra en el título, la descripción o los hashtags.

**Palabras que pueden frenar el alcance** (accidentes, explosiones)

| Evitar | Usar |
|---|---|
| explota, explosión, detonador | libera presión de golpe, se infla en milisegundos, iniciador |
| muerte, mata, muertos | consecuencias graves, puede costar vidas (solo si es indispensable) |
| choque brutal, accidente fatal | impacto, falla |
| sangre, heridos, víctimas | daños, personas afectadas |
| ataque, sabotaje, arma | corte intencional, interferencia |

Suavizar la palabra no es esconder el riesgo. Si el objeto guarda energía al abrirlo (microondas, airbag, fuentes, resortes de portón), va un cartel «No lo abras en casa» y el guion no da pasos para desarmarlo.

## Lenguaje visual
Vertical 1080×1920, 30 fps. *Clean cutaway / isometric industrial*: un objeto real, mitad carcasa opaca y mitad interior expuesto (o en wireframe).

| Color | Hex | Significa siempre lo mismo |
|---|---|---|
| Gris azulado oscuro mate | `#0B1117` | Fondo |
| Gris titanio | `#2A3441` | Carcasa y estructura |
| Blanco humo | `#E6EDF3` | Cara del corte, piezas secundarias y texto |
| Cian eléctrico | `#00E5FF` | Lo que funciona: datos, luz, energía, fibra, señal |
| Naranja industrial | `#FF5722` | Lo que sufre: calor, fricción, tensión, alerta, falla |

- **La cara cortada va en blanco humo**: es la firma del canal y hace que el corte se lea en un segundo.
- El naranja se guarda. En el mecanismo solo aparece si el calor o la fricción son parte del funcionamiento; en la falla, reemplaza al cian en la misma pieza que venía brillando.
- Titanio sobre el fondo casi no contrasta (≈ 1,5:1): la silueta depende de una luz de contorno.
- **Texto en pantalla:** Space Grotesk para cifras y rótulos, Inter para bajadas. Una etiqueta por vez, de 1 a 5 palabras, con cifras («70 km»; se puede sumar «43 mi»). Con línea guía a la pieza, dentro de x 60–940, y 250–1450, para que no la tape la interfaz.
- Subtítulos sincronizados en y ≈ 1500, palabra activa en cian (naranja en la falla).
- Objetos genéricos: sin marcas, logos ni diseños reconocibles de un fabricante.
- **Cámara:** nunca quieta más de 3 s y siempre con motivo (entra, sigue la señal, rodea la falla). Las transiciones se hacen *a través* del objeto: atravesar la carcasa, seguir el pulso, barrido del plano de corte. Corte seco solo al entrar en la falla.
- La escena 6 termina con el objeto entero y quieto un instante: de ahí el plano de corte barre hacia el final con las cuentas.

## Prompt de Blender: lo que no puede faltar
Escribilo para que alguien (o Claude con `bpy`) arme la escena sin preguntar: medidas reales, nombres de objetos, valores numéricos y cuadros. Estas decisiones evitan los errores típicos:
- **Vista `Standard`, no AgX ni Filmic**: esas vistas desaturan y la paleta deja de coincidir con los hex. Con emisión 1.0 en `Standard`, `#00E5FF` sale exacto; el resplandor se agrega en composición (Glare/Bloom), no subiendo la emisión.
- **Cámara en perspectiva con lente larga (85–100 mm) en ángulo isométrico** (35° de elevación, 45° de giro). La ortográfica no sirve para «entrar» al objeto: acercarse no cambia el encuadre.
- **Formato vertical:** un objeto alargado (cable, eje, riel) acostado en isométrica ocupa un tercio del cuadro. Girá la cámara sobre su eje ≈ 30° para que lo cruce en diagonal empinada, y mostrá una punta cortada.
- **Corte:** Boolean *Difference* con un cubo `CORTE` sobre la carcasa (pared con espesor real), material blanco humo en el cubo y *Materials: Transfer*, para que lo herede la cara cortada. Animar ese cubo es el «barrido de corte». Con varias capas, un cubo por capa y cada uno arranca más adelante: quedan escalonadas y se leen todas.
- **Luz:** clave grande y alta del lado del corte, relleno del lado de la punta y **dos** luces de contorno frías, una por borde. Con una sola, el titanio se funde con el fondo.
- **Metales neutros:** el cobre o el bronce van en blanco humo metálico; en su color real se confunden con el naranja de falla.
- **Escala:** modelá en una unidad cómoda (p. ej. 1 unidad = 1 cm) y anotala. Si una pieza real es demasiado fina para verse, exagerala y aclaralo como «fuera de escala».

## Entregables (siempre los 4, en este orden)

````markdown
# Ep. NN · <Tema>

## 1. Guion de locución
```text
<6 párrafos separados por una línea en blanco: gancho / paso 1 / paso 2 / paso 3 / falla / cierre. Sin rótulos, sin cifras, sin acotaciones.>
```
<N> palabras · ≈ <seg> s a 3,07 palabras/s

## 2. Escenas
### Escena 1 · Gancho · 0–3 s (cuadros 0–90)
- **Se ve:** <objeto, corte, piezas, qué va en `#00E5FF` y qué en `#FF5722`>
- **Cámara y transición:** <movimiento en Blender; cómo pasa a la siguiente en Remotion>
- **Texto en pantalla:** `<ETIQUETA DE 1–5 PALABRAS>` → `<OTRA, SI HACE FALTA>`
<… una por párrafo, 6 en total>

## 3. Prompt para Blender 3D
```text
ESCENA Y RENDER · GEOMETRÍA PRINCIPAL · CORTE · MATERIALES · ILUMINACIÓN · CÁMARA · ANIMACIÓN CLAVE (por cuadros) · EVITAR
```

## 4. SEO de publicación
- **Títulos:** 3 opciones de hasta 60 caracteres, cada una con un ángulo distinto (contraste, pregunta, falla)
- **Descripción:** 2 líneas; la primera funciona sola y la segunda suma la palabra alternativa por región
- **Hashtags:** 5 (`#CorteTecnico`, uno amplio y tres del tema)

**Respaldo:** <cada cifra del guion → fuente con enlace; lo que no se pudo confirmar, dicho con todas las letras>
````

El bloque del punto 1 se pega directo en ElevenLabs, así que no lleva nada que no se lea en voz alta. Si el usuario pide solo una parte («solo el guion»), entregá esa parte.

## Si estás en el repositorio del canal
- Guardá el paquete en `episodios/epNN-<tema>/paquete.md`, además de mostrarlo, y anotalo en la tabla de episodios del `README.md`. El número es el siguiente libre, salvo que el usuario diga otro.
- **Voz:** Tony, «Tony - Expressive, Fast and Spontaneous» de ElevenLabs. Tiene acento de España: el texto sigue en español neutro, sin «vosotros», «coger» ni «vale».
- Generar voz gasta créditos: solo con el OK del usuario al guion. No se publica nada ni se anuncia un MP4 que no existe.
