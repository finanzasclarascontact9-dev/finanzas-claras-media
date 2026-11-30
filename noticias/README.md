# Noticias diarias con MONE (0 créditos)

Video vertical 1080x1920 (~60-75 s) "Las 3 noticias de finanzas de hoy" presentado por MONE.

```
bash noticias/make.sh episodio.json salida.mp4     # ~3-4 min
```

Todo es gratis: voz Kokoro local (`em_alex`), música de noticiero generada por código (`music.py`),
animación GSAP capturada con Playwright, mezcla ffmpeg. `make.sh` instala lo que falte.

## episodio.json

```json
{ "date_label": "MAR 1 DIC",
  "ticker": "titulares cortos separados por  •  ",
  "lines": [ {"say": "texto que lee MONE", "cap": "subtítulo corto (≤ 75 caracteres)", "scene": {...}} ] }
```

- `say`: números ESCRITOS CON LETRA para que la voz los lea bien ("diecinueve sesenta y siete", "tres punto once por ciento"). Siglas difíciles en palabras ("impuesto sobre la renta" en vez de ISR). Frases de ≤ 30 palabras.
- Estructura recomendada (9 líneas): intro · noticia 1 (2 líneas) · consejo práctico · noticia 2 (2 líneas) · noticia 3 (2 líneas) · cierre. Mínimo intro + 3 noticias + cierre.
- La primera escena es `intro` y la última `outro`. Las escenas con `badge` (1, 2, 3) abren cada noticia.

### Tipos de escena (ver `ejemplo_2026-11-30.json`)
| type | campos |
|---|---|
| `intro` | — |
| `stat` | badge, title, subtitle, counter{label,prefix,suffix,from,to,decimals,comma,sign,color,size}, pills[{text,color}], chips[], note, source |
| `flow` | title, subtitle, left{title,sub,counter}, right{title,sub}, direction ("out" México→mundo / "in"), note, pill, source |
| `compare` | title, subtitle, a{label,value}, b{label,value}, pill, note, source |
| `bars` | title, subtitle, values[], labels[] (≤ 12), pill, source |
| `hbars` | title, subtitle, items[{label,value,text}] (≤ 3), source |
| `outro` | title, text |

Colores: red, green, yel, white, panel. Títulos ≤ 30 caracteres; pills ≤ 32.

## Reglas editoriales
- Solo datos verificados en al menos una fuente del día; la fuente va en `source`. Nunca inventar cifras.
- Sin nombres de bancos ni recomendaciones de productos; no dar consejos de inversión. Aviso legal ya está en pantalla.
- Solo gráficos dibujados (sin fotos de prensa ni logos).
