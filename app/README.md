# Marketing Agent – aplikace

Webová aplikace s týmem: úvodní stránka, karty agentů a chat s každým z nich.
Běží jako soukromý artefakt na claude.ai: https://claude.ai/artifact/8sak4BLuwd3e9nZZcpCLeB

- `index.html` – celá aplikace
- `skills.json` – obsah všech 53 skillů (agenti si je načítají během chatu)
- `build_skills.py` – po úpravě skillů znovu vygeneruje `skills.json` (`python3 app/build_skills.py` z kořene repa)

Chat používá Clauda z účtu toho, kdo stránku otevře. Konverzace a „Můj produkt“ se ukládají soukromě každému uživateli.
