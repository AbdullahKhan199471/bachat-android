"""Build the public GitHub Pages site: download/guide page at / and the web app at /app/.
Usage: python3 make_site.py <guide.src.html> <mark.b64> <out_dir>"""
import sys, shutil, os
src, markf, out = sys.argv[1:4]
here = os.path.dirname(os.path.abspath(__file__))
mark = open(markf).read().strip()
body = open(src).read().replace("__MARK__", mark).replace("__APPURL__", "app/").replace("__VER__", open("release-version.txt").read().strip())
title_end = body.index("</title>") + len("</title>")
head_bits, rest = body[:title_end], body[title_end:]
page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
{head_bits}
<meta name="description" content="Download Bachat, a free offline money tracker, for Android and iPhone, with a guide to using it.">
<meta name="theme-color" content="#0F4652">
<link rel="icon" href="app/icons/icon-192.png">
<link rel="apple-touch-icon" href="app/icons/apple-touch-icon.png">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Nastaliq+Urdu:wght@700&text=%D8%A8%DA%86%D8%AA&display=swap">
<style>[hidden]{{display:none!important}}body{{margin:0}}</style>
</head>
<body>
{rest}
</body>
</html>
"""
os.makedirs(out, exist_ok=True)
open(os.path.join(out, "index.html"), "w").write(page)
app = os.path.join(out, "app")
shutil.rmtree(app, ignore_errors=True)
shutil.copytree(os.path.join(here, "www"), app)
open(os.path.join(out, ".nojekyll"), "w").close()
print("site built:", out)

import json, os
open(os.path.join(sys.argv[3] if len(sys.argv)>3 else ".", "version.json"), "w").write(json.dumps({"version": open("release-version.txt").read().strip()}))
