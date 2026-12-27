Versão atual (v2, voz natural): Qwen3-TTS 1.7B (Apache 2.0) em `~/.qwen-tts`: `gera.py am.json` cria a voz do Nico, `gera.py full.json` a dona Célia e a Lia, `clona.py cl.json` grava as falas (scripts em `qwen/`).
Depois: `python3 voz_natural.py A1 B1 C1 D2 E1 F1 G1 H2 I1` (escolhe as tomadas e refaz os tempos), `python3 som.py`, `node render.cjs saida.mp4 0 2325` e juntar com ffmpeg.
`tempos.json` guarda os tempos em que as cenas foram escritas (voz antiga, `voz.py`); `tempos_voz.json` converte para a voz atual.
Prévia no navegador: `historia.html#play`. Fontes: Montserrat e Patrick Hand (OFL).
