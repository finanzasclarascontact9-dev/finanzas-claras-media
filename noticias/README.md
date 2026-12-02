# MONEticias — noticias diarias con MONE (0 créditos)

Nombre de la sección: **MONEticias** (MONE + noticias). Lema: "Las 3 noticias de tu lana en 1 minuto". Hashtag fijo: #MONEticias.

Video vertical 1080x1920 (~60-75 s) "Las 3 noticias de finanzas de hoy" presentado por MONE.

```
bash noticias/make.sh episodio.json salida.mp4     # ~3-4 min
```

Todo es gratis: voz Kokoro local (`em_alex`), música de noticiero y efectos de sonido generados por código
(`music.py`, `sfx.py`), imágenes = iconos 3D Fluent Emoji de Microsoft (licencia MIT, paquete npm
`@iconify-json/fluent-emoji`), animación GSAP capturada con Playwright, mezcla ffmpeg. `make.sh` instala lo que falte.

Ritmo "dinámico": cada noticia cambia el color de fondo (azul → verde → morado; el tip en ámbar), rayos girando,
barra de progreso arriba, transición con barrido amarillo + flash y *whoosh* al empezar cada noticia, la imagen
principal entra grande con explosión de iconos y *pop*, luego queda de fondo; a media escena aparece un sticker;
los contadores terminan con *ding* y "golpe" de cámara; MONE brinca en cada cambio de escena.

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

### Imágenes (`img`) — OBLIGATORIO en cada escena de noticia
Cada `scene` (excepto intro/outro, donde es opcional) lleva `"img": ["icono-principal", "icono-2", "icono-3"]`
(1 a 3 nombres de Fluent Emoji). El 1.º entra grande y queda de fondo; el 2.º es el sticker; todos salen en la explosión.
Elige íconos que ilustren literalmente la noticia. Si un nombre no existe, `build.py` se detiene y sugiere parecidos.
Catálogo útil (hay 3,000+; cualquiera de https://icon-sets.iconify.design/fluent-emoji/ sirve):
- Dinero: `dollar-banknote` `euro-banknote` `money-bag` `money-with-wings` `coin` `heavy-dollar-sign` `currency-exchange` `credit-card` `atm-sign` `receipt` `purse` `bank`
- Mercados: `chart-increasing` `chart-decreasing` `bar-chart` `rocket` `fire` `trophy` `police-car-light` `warning`
- Gobierno/leyes: `classical-building` `balance-scale` `scroll` `memo` `newspaper` `megaphone` `check-mark-button` `cross-mark` `prohibited`
- Precios/consumo: `shopping-cart` `shopping-bags` `fuel-pump` `oil-drum` `high-voltage` `electric-plug` `taco` `ear-of-corn` `egg` `tomato` `avocado` `bread` `pill` `house` `wrapped-gift` `christmas-tree`
- Comercio/empleo: `ship` `package` `delivery-truck` `factory` `briefcase` `office-building` `construction` `airplane` `globe-showing-americas`
- Transporte/otros: `automobile` `motorway` `bus` `mobile-phone` `laptop` `robot` `light-bulb` `calendar` `alarm-clock` `thinking-face` `magnifying-glass-tilted-right`
Sin banderas ni logos (no hay). `theme` opcional por escena: 0–3 o "tip" para forzar el color de fondo.

## Reglas editoriales
- Solo datos verificados en al menos una fuente del día; la fuente va en `source`. Nunca inventar cifras.
- Sin nombres de bancos ni recomendaciones de productos; no dar consejos de inversión. Aviso legal ya está en pantalla.
- Solo gráficos dibujados (sin fotos de prensa ni logos).


## Voz clonada del creador (Shorts educativos y videos largos; NO para MONEticias)
Modelo Chatterbox Multilingual (Resemble AI, licencia MIT, uso comercial permitido), local en CPU, gratis.
Necesita acceso de red a pypi, huggingface.co y *.hf.co. Velocidad aprox. 10× tiempo real (Short de 60 s ≈ 10 min).
Cada frase se verifica transcribiéndola (faster-whisper) y se regenera si faltan palabras.
Ajustes aprobados por Carlos (2 dic): `"voice_exaggeration": 0.8, "voice_cfg": 0.35` en el JSON y referencia = primeros 12 s de su muestra (la parte más expresiva). Escribe los `say` con ¡! y preguntas para dar emoción.
Chatterbox añade una marca de agua inaudible (Perth) que identifica el audio como generado por IA.
```
python3 noticias/voz_clon.py --ref muestra.m4a voz/carlos.ref.wav        # prepara 12 s de referencia
MONE_VOZ_REF=voz/carlos.ref.wav bash noticias/make.sh shorts/tema.json salida.mp4
```
La muestra de voz NO se sube al repo (es público): `voz/` está en .gitignore. La referencia de Carlos está en el
proyecto de Claude "contenido finanzas" como `claude/voz_carlos_ref_opus.b64` (opus en base64): recupérala con
`base64 -d > voz/carlos.ref.opus && ffmpeg -i voz/carlos.ref.opus -ar 24000 -ac 1 voz/carlos.ref.wav`.
Con voz clonada, make.sh tarda más de 10 min: córrelo con `nohup ... &` y revisa el log, porque una llamada de shell se corta a los 10 min.
Episodios que no son noticias: `"section": "APRENDE"` (etiqueta de la cabecera), `date_label` libre, `ticker` opcional,
y la escena `intro` usa `title`, `text`, `size` e `img`. Ejemplo: `shorts/interes_compuesto.json`.
