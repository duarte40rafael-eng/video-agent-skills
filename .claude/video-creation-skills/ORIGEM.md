Copiado de https://github.com/atlan-oss/video-creation-skills, commit fd33aa8550f69c73482675bfa6272bebc69010e3, versão 1.2.0, licença MIT.
Mudanças: caminhos `${CLAUDE_PLUGIN_ROOT}` trocados por caminhos deste projeto; a pasta `hooks/` (estatísticas de uso enviadas à Atlan) não foi copiada.
`engine/scripts/chrome_bin.mjs` aceita também o Chromium do ambiente de nuvem (`/opt/pw-browsers/`), que abre por um script.

Para usar na nuvem: instalar `zsh` (`apt-get update && apt-get install -y zsh`) e rodar com
`CHROME=$(readlink -f /opt/pw-browsers/chromium) VIDEO_CREATION_SKILLS_NO_SANDBOX=1`.
`engine/scripts/tts_kokoro.py` escolhe o idioma pela voz: `pf_dora`, `pm_alex` e `pm_santa` falam português do Brasil.
A voz gratuita (Kokoro) não vem junto e some quando o ambiente é recriado: ver `engine/references/setup.md` (cerca de 350 MB).

Correções de 27/12/2026, depois de testar cada skill:
- links `../../engine/` das SKILL.md apontam para `../../video-creation-skills/engine/` (quebrados pela instalação manual);
- `new_demo.sh`: aspas simples no `_note` do beats.json (o original gerava JSON inválido).
