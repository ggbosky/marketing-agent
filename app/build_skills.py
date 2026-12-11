"""Build app/skills.json from skills/*/SKILL.md (run from repo root: python3 app/build_skills.py)."""
import json, os, re

out = {}
for name in sorted(os.listdir("skills")):
    p = os.path.join("skills", name, "SKILL.md")
    if not os.path.isfile(p):
        continue
    txt = open(p, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n", txt, re.S)
    front, body = (m.group(1), txt[m.end():]) if m else ("", txt)
    d = re.search(r'^description:\s*"?(.*?)"?\s*$', front, re.M)
    out[name] = {"d": d.group(1) if d else "", "b": body.strip()}
with open("app/skills.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
print(len(out), "skills,", os.path.getsize("app/skills.json"), "bytes")
