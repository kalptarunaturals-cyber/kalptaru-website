import json, sys, os, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import enc, age, lon
DATE = "2026-12-01"
out = []
for mod in (lon, age, enc):          # build order: last built shows first on the index
    for p in reversed(mod.POSTS):
        p = dict(p); p["date"] = DATE; p["read_min"] = max(4, round(len(__import__("re").sub("<[^>]+>"," ",p["body"]).split())/180)+1)
        p["body_html"] = p.pop("body"); p.setdefault("og_logo", {"nabs":"nabsolute.png","kn":"sch.png"}.get(p["principal"], p["principal"] + ".png"))
        f = f"tools/specs/{DATE}-{p['slug']}.json"
        json.dump(p, open(f, "w"), ensure_ascii=False, indent=1)
        r = subprocess.run(["python3", "tools/blog_tool.py", "build", "blog/_shell.html", "blog/posts.json", f, "."], capture_output=True, text=True)
        print(p["slug"], len(p["seo_title"]), len(p["desc"]), r.stdout.strip(), r.stderr.strip()[-300:])
