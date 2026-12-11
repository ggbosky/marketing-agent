# Marketing Agent – aplikace

Webová aplikace s týmem: úvodní stránka, karty agentů a chat s každým z nich.
Běží jako soukromý artefakt na claude.ai: https://claude.ai/artifact/8sak4BLuwd3e9nZZcpCLeB

- `index.html` – celá aplikace
- `skills.json` – obsah všech 53 skillů (agenti si je načítají během chatu)
- `build_skills.py` – po úpravě skillů znovu vygeneruje `skills.json` (`python3 app/build_skills.py` z kořene repa)

Na claude.ai chat používá Clauda z účtu toho, kdo stránku otevře. Jinde (např. GitHub Pages: https://ggbosky.github.io/marketing-agent/) si stránka řekne o vlastní API klíč od Anthropicu; ten zůstává jen v prohlížeči a používá model Claude Opus 5.5 přes oficiální SDK. Konverzace a „Můj produkt“ se ukládají soukromě každému uživateli.
