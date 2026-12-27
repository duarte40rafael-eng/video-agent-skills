# Mensagem das 3h07: refazer o vídeo
Copie Inter.ttf e Montserrat.ttf de `.claude/skills/short-editing/engine/fonts/` para esta pasta, rode `short.mjs capture <projeto> source/historia.html --dur 34 --out assets/video.mp4` (com `SHORT_EDITING_DRIVER=macos`), depois `python3 source/som.py`, e junte `assets/video.mp4` + `assets/mix.wav` com ffmpeg.
A trilha vem de `assets/music/thriller.mp3`, gerada por `engine/music.mjs`.
