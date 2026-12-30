# Corte Técnico (@cortetecnico)

Canal vertical (1080×1920, 30 fps, 48–58 s) de ingeniería invisible: cómo funcionan por dentro las máquinas y los sistemas, en cortes 3D. **Todo episodio se hace con la skill `corte-tecnico`** (`.claude/skills/corte-tecnico/`): ahí están la estructura del guion, la paleta, las reglas de locución y los 4 entregables. Este archivo no las repite.

## Cómo trabajar
- Al usuario se le habla en español rioplatense; lo que va al video y a la publicación, en español neutro con tuteo.
- **Sin preguntar:** investigar, escribir el paquete, pasar el revisor, corregir, hacer commit y push.
- **Consultar antes:** generar voz (gasta créditos), cambiar un guion que escribió el usuario, abrir un PR. **Publicar, nunca**: lo sube el usuario.
- Cada cifra lleva fuente con enlace. Si no se pudo abrir la página original, se dice.
- **Este repositorio es público:** nada de claves, datos personales, clientes ni referencias a otros proyectos del usuario.

## Carpetas
- `episodios/epNN-<tema>/paquete.md`: guion, escenas, prompt de Blender y SEO de cada episodio.
- `.claude/skills/corte-tecnico/ejemplos/`: el Ep. 01 completo y su escena base renderizada, como vara de calidad.

## Voz
«Tony - Expressive, Fast and Spontaneous» (`851ejYcv2BoNPjrkw93G`), elegida por el usuario. Lee a **3,07 palabras por segundo**: para 48–58 s hacen falta 135–160 palabras (los últimos 4,5 s son el final con las cuentas, sin voz). Tiene acento de España; el guion sigue en español neutro.

## Pendiente
- **Motor de producción (Remotion, Blender, narración) sin instalar:** hoy el repo entrega el paquete, no el MP4.
