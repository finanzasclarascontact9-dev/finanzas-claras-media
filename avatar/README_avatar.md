# Moneda Lupa — avatar de Finanzas Claras

Mascota oficial del canal: moneda dorada con lentes redondos y lupa. Se usa PREFERENTEMENTE al principio y al final de los videos de finanzas (intro/cierre); el resto se decide sobre la marcha.

## Paleta
Marino #081024 · panel #13224a · amarillo #FFD54A · dorado #E0A800 · coral #FF5C5C · claro #C9D4F2

## Piezas (en el repo de medios: avatar/)
- pack/svg y pack/png: poses firma, contento, sorprendido, preocupado, pensando, explicando, celebrando (PNG transparente 600x660)
- Bocas para lip-sync (cuerpo "contento"): boca_cerrada, boca_media, boca_abierta, boca_o
- perfil.svg (1080x1080), portada.svg (1640x624), hoja_expresiones.png
- Fuente: lib.js (partes y poses) + build.js (genera todo con Node + Playwright)

## Cómo usarlo en videos
- Intro: pose "firma" (con lupa) 1–2 s + lema.
- Cierre: "contento" o "celebrando" + llamado a la acción.
- Hablar: alternar boca_cerrada/media/abierta/o al ritmo del audio Kokoro (pipeline HyperFrames en /tmp/claude-0/hf).
- Sorprendido/preocupado/pensando para ganchos o momentos de tensión del guion.
