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

### Hook, personalidad y fotos (desde el 2 dic 2026)
- **Hook (OBLIGATORIO, primera línea)**: escena `hook` en vez de saludar. Se ve completa desde el primer cuadro (miniatura del feed).
  `{"type":"hook","title":"El dólar *BAJÓ*… pero esto *SÍ VA A SUBIR*","tag":"ÚLTIMA HORA","counter":{...},"text":"Las 3 noticias de tu lana hoy","photo":"URL","img":["icono","sticker"]}`
  - `title` ≤ 10 palabras; entre `*asteriscos*` va lo que se resalta en amarillo. `tag` opcional (por defecto "HOY · 2 DIC"). `counter`, `text`, `photo`, `img` opcionales.
  - `say` del hook: ≤ 2.5 s (≈ 15 palabras), sin "hola". Debe ser 100 % verdadero y su promesa se cumple dentro del video.
  - Fórmulas (rotarlas): giro ("bajó… pero esto sube"), pregunta al bolsillo ("¿cobras en dólares? hoy te dan menos"), número impacto, alerta útil ("antes de cambiar dólares, mira esto"), consecuencia para ti, bucle abierto ("la 3 es la que más te pega").
- Contadores: `from` debe ser un valor real anterior (p. ej. el cierre previo) o 0, para que la animación no sugiera un dato falso.
- **Intro corto** (segunda línea, opcional): escena `intro` después de un hook se vuelve un "sting" de marca (MONEticias + fecha). `say` ≤ 10 palabras: "Soy MONE, y estas son tus tres noticias de hoy."
- **Expresión de MONE** por línea: `"mood"`: firma, contento, celebrando, sorprendido, preocupado, explicando, pensando (por defecto: hook→sorprendido, tip→explicando, cierre→celebrando).
- **Reacción** por línea: `"react": {"text":"¡Uff!","icon":"face-screaming-in-fear"}` (≤ 8 caracteres, aparece junto a MONE con *pop*). Úsala en 2–3 líneas, no en todas.
- **Foto de stock** por escena: `"photo": "URL o ruta del repo"`. Entra nítida al inicio de la escena (sustituye al icono grande), luego se oscurece y hace zoom lento. Fuente gratis: Orshot `orshot_search_stock_media` con `provider: "pixabay"` (las de Unsplash dan URL de images.unsplash.com, que no está permitida; storage.orshot.com sí lo está desde el 2 dic) ( uso comercial sin atribución, búsqueda en inglés de 1–3 palabras, `orientation: vertical`) → `orshot_use_stock_media` con el `ref` → URL `https://storage.orshot.com/...`. Si la descarga falla, la escena sale solo con iconos (aviso en el log). La foto debe mostrar literalmente la noticia (billetes, gasolinera, súper, fábrica…); sin logos, marcas ni rostros de personas reales identificables en contexto engañoso.
- **Variedad de fotos (pedido del usuario)**: cada foto del episodio muestra una escena DISTINTA. Máximo UNA foto de billetes/monedas/efectivo por episodio; las demás muestran el lado humano o el lugar de la noticia: personas (familia haciendo cuentas, trabajador, comprador), lugares (súper, mercado, gasolinera, puerto, fábrica, aeropuerto, oficina, casa de cambio), objetos (carrito, celular, calculadora, camión, barco de carga, petróleo). Varía plano (cerca/lejos), color y si hay personas. Ej.: tipo de cambio → viajero en aeropuerto o casa de cambio; inflación → carrito de súper o mercado; remesas → familia con celular; empleo → trabajadores; gasolina → bomba de gasolina.
- **Variante visual por día**: los colores de cada noticia y el barrido cambian según el día de `date_label` (o `"variant": 0–2`).
- Tono: como plática ("el dólar se puso en…", "esto pega en tu súper"), una pregunta al público dentro del video y ejemplos concretos.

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
