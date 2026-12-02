# Shorts educativos con la voz de Carlos (0 créditos)

Formato aprobado por Carlos (2 dic 2026): mismo estilo dinámico que MONEticias (MONE, iconos 3D, fondos por escena,
transiciones, efectos), etiqueta "APRENDE", y la voz clonada de Carlos con emoción. Ejemplo: `interes_compuesto.json`.

## Receta para un Short nuevo (tema + título dados)
1. **Guion** `shorts/<slug>.json` (copia la estructura de `interes_compuesto.json`):
   - `"section": "APRENDE"`, `"date_label": "FINANZAS 101"`, `ticker` con 3-4 ideas clave en mayúsculas,
     `"voice_exaggeration": 0.8`, `"voice_cfg": 0.35`.
   - 5-7 líneas, 40-60 s en total: intro con gancho en pregunta (escena `intro` con `title` ≤ 18 caracteres, `size` 92,
     `text`, `img`) · 3-4 escenas con `badge` 1..3 y gráfico (stat/compare/bars/hbars/flow) · 1 escena de consejo ·
     outro `{"type":"outro","title":"SÍGUEME","text":"Finanzas claras, en 1 minuto"}` con say "¡Sígueme para aprender finanzas en un minuto!".
   - `say` con números en letra, frases ≤ 25 palabras, con ¡! y preguntas (da emoción a la voz). `cap` ≤ 75 caracteres.
   - Ejemplos con cifras = "Ejemplo ilustrativo" en el subtitle; cuentas correctas (verifícalas con python).
     Sin nombres de bancos, productos ni recomendaciones de inversión. `img` con 2-3 iconos (catálogo en noticias/README.md).
2. **Voz**: recupera la referencia del proyecto de Claude ("contenido finanzas", doc `claude/voz_carlos_ref_opus.b64`):
   guarda el texto en `voz/carlos.ref.b64`, luego
   `mkdir -p voz && base64 -d voz/carlos.ref.b64 > voz/carlos.ref.opus && ffmpeg -y -i voz/carlos.ref.opus -ar 24000 -ac 1 voz/carlos.ref.wav`.
   NUNCA subas `voz/` al repo (es público).
3. **Render** (≈ 20-25 min; la shell se corta a los 10 min, así que en segundo plano):
   `nohup env MONE_VOZ_REF=voz/carlos.ref.wav bash noticias/make.sh shorts/<slug>.json videos/shorts/<slug>.mp4 > /tmp/<slug>.log 2>&1 &`
   y revisa el log cada ~8 min hasta ver `LISTO`. Las líneas "palabras ok" deben ser ≥ 0.75.
4. **Revisión**: un cuadro por escena (starts[i]+durs[i]/2 de timing.json en el directorio de trabajo) en una hoja; míralo.
   Si algo se encima o se corta, ajusta el JSON y repite (máx. 1 vez).
5. **Commit** de JSON + MP4, `git push origin HEAD:main`, y súbelo con vidiq_video_upload usando
   `https://raw.githubusercontent.com/finanzasclarascontact9-dev/finanzas-claras-media/<SHA>/videos/shorts/<slug>.mp4`.
