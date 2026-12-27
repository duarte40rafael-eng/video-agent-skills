# Mensagem das 3h07 v2: refazer o vídeo
1. Copie Inter.ttf e Montserrat.ttf de `.claude/skills/short-editing/engine/fonts/` para esta pasta.
2. `python3 source/som.py` gera `assets/mix.wav` (precisa de `enquete.mp3` e `thriller.mp3`, criadas por `engine/music.mjs`).
3. `node source/render.cjs assets/p0.mp4 0 566` (e os outros trechos até o quadro 2265, em paralelo).
4. Junte os trechos e o som com ffmpeg (concat). `node source/shot.cjs stills/x.png 5 20 40` mostra quadros soltos.
