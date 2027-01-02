Versão atual (v5, voz VoxCPM2, Apache 2.0, em `~/.voxcpm`): voz do Nico criada por descrição (`voxcpm/a.json`, a1) e usada como modelo nas falas (`voxcpm/n.json`, `c.json`). Sem troca de timbre e sem copiar a voz de ninguém.
Refazer: `python voxcpm/fala.py n.json`, `python3 voz_natural.py A1 B1 C1 D1 E1 F1 G1 H1 I1`, `python3 som.py`, `node render.cjs saida.mp4 0 2086` e juntar com ffmpeg. Exige `torch==2.8`.
As notas abaixo são das versões anteriores.

Versão atual (v4, voz brasileira): `qwen/clona.py` com a amostra pt-BR (`~/.qwen-tts/br_all.json`, tomadas em `tbr/`) e depois `voz-br/troca.py` (timbre do narrador de IA, em `takes_br/`). Detalhes em `voz-br/README.md`.
Antes (v2/v3): Qwen3-TTS 1.7B (Apache 2.0) em `~/.qwen-tts`: `gera.py am.json` cria a voz do Nico, `gera.py full.json` a dona Célia e a Lia, `clona.py cl.json` grava as falas (scripts em `qwen/`).
Depois: `python3 voz_natural.py A2 B1 C3 D3 E2 F1 G2 H1 I2` (escolhe as tomadas e refaz os tempos), `python3 som.py`, `node render.cjs saida.mp4 0 2263` e juntar com ffmpeg.
`tempos.json` guarda os tempos em que as cenas foram escritas (voz antiga, `voz.py`); `tempos_voz.json` converte para a voz atual.
Prévia no navegador: `historia.html#play`. Fontes: Montserrat e Patrick Hand (OFL).
