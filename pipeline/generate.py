"""Usage: python generate.py pages_dir --chapter eye [--style tanglish|pure]
pages_dir holds page images (render PDF: pdftoppm -r 150 -png book.pdf pages/p)."""
import argparse, glob, json, os, sys
from google import genai
from google.genai import types
from prompts import *

MODEL = "gemini-2.5-flash"  # change to the model you have access to
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

def call(prompt, images, style):
    parts = [types.Part.from_bytes(data=open(p, "rb").read(), mime_type="image/png") for p in images]
    parts.append(prompt)
    r = client.models.generate_content(model=MODEL, contents=parts, config=types.GenerateContentConfig(
        system_instruction=SYSTEM.format(style=style), response_mime_type="application/json"))
    return json.loads(r.text)

ap = argparse.ArgumentParser(); ap.add_argument("pages"); ap.add_argument("--chapter", required=True)
ap.add_argument("--style", default="simple Tamil mixed with English terms (Tanglish allowed)")
a = ap.parse_args()
imgs = sorted(glob.glob(os.path.join(a.pages, "*.png")))
concepts = call(CONCEPT_SPLIT, imgs, a.style)
pack = {"chapter": a.chapter, "status": "DRAFT_UNREVIEWED", "concepts": []}
for c in concepts:
    item = call(CONCEPT_PACK.replace("{concept}", json.dumps(c, ensure_ascii=False)), imgs, a.style)
    item.update({k: c[k] for k in ("title_ta", "title_en", "prereq", "page")})
    text = item["explain_ta"]["standard"]
    item["check"] = call(BACKTRANSLATE.replace("{text}", text).replace("{source}", c["title_en"]), imgs, a.style)
    item["reviewed"] = False
    pack["concepts"].append(item); print("done", c["id"], file=sys.stderr)
json.dump(pack, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content", "pack.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
