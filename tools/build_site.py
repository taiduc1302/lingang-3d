"""Lingang 3D page as a static site (one HTML file plus a preview image, the drawings PDF and the estimate workbook), ready for GitHub Pages.
python tools/build_site.py --page lingang.html --out docs --estimate estimate.json --file drawings.pdf --file estimate.xlsx
    [--yt URL] [--article URL] [--url URL] [--repo URL] [--og image]
The page is the kit's single-file build of the interactive scene with its texts in five languages (scene/i18n.js); this adds the overlay
(welcome card, stage rail, player buttons, language menu, cost panel), the estimate numbers and the preview tags. With --yt "" the film links are left out."""
import argparse, json, pathlib, re, shutil
from PIL import Image
import add_inside
p = argparse.ArgumentParser(); p.add_argument("--page", required=True); p.add_argument("--out", required=True)
p.add_argument("--yt", default="https://youtu.be/yH6Sb2yTNLs"); p.add_argument("--article", default="https://www.linkedin.com/newsletters/applied-ai-for-estimating-7492958600961675265")
p.add_argument("--url", default=""); p.add_argument("--og", default=""); p.add_argument("--repo", default="")
p.add_argument("--estimate", required=True, help="the estimate as JSON: groups, total, owner_usd_per_w"); p.add_argument("--file", action="append", default=[], help="a file to serve beside the page (the drawings PDF, the estimate workbook)")
o = p.parse_args(); out = pathlib.Path(o.out); out.mkdir(parents=True, exist_ok=True); here = pathlib.Path(__file__).resolve().parent
html = pathlib.Path(o.page).read_text(encoding="utf-8")
if "window.GLB" in html: html = add_inside.add(html)          # the fit-out of the cylinder: web/models and web/inside.js. The tests build a page without models
# The kit embeds its whole texture set. This scene reads only concrete, dry_mud, rust and sky_band (recorded with a Proxy on FILES.tex while
# every stage played, 2026-12-21); the plant sheet alone is 12 MB. Unread ones are swapped for a 1 x 1 image so the page loads in half the time.
UNREAD = ["asphalt", "brushed", "grass", "gravel", "gravel_n", "leaves", "plants", "rock", "rock_n", "soil", "soil_n"]; n0 = len(html)
i0 = html.index('window.FILES = {"tex": {'); i1 = html.index('"env":', i0); tex = html[i0:i1]
for k in UNREAD:
    tex, n = re.subn(r'"%s": "data:image/[a-z]+;base64,[A-Za-z0-9+/=]+"' % k, '"%s": "data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7"' % k, tex)
    assert n == 1, (k, n)
html = html[:i0] + tex + html[i1:]; print("unread textures left out:", round((n0 - len(html)) / 1e6, 1), "MB")
ovp = here / "overlay.html"; ovp = ovp if ovp.exists() else here.parent / "web" / "overlay.html"          # beside the script, or in web/ of the repository
ov = ovp.read_text(encoding="utf-8").replace("__ARTICLE__", o.article)
if o.yt: ov = ov.replace("__YT__", o.yt)
else:
    ov = re.sub(r'\s*<a class="hot wide" id="xo-film" href="__YT__".*?</a>', "", ov, flags=re.S); ov = re.sub(r'\s*<a class="xo-yt" href="__YT__".*?</a>', "", ov, flags=re.S)
if o.repo: ov = ov.replace("__REPO__", o.repo)
else: ov = re.sub(r' · <a href="__REPO__".*?</a>', "", ov, flags=re.S)
assert "__YT__" not in ov and "__REPO__" not in ov and "__ARTICLE__" not in ov, "placeholder left"
E = json.load(open(o.estimate, encoding="utf-8"))
est = {"groups": E["groups"], "total": E["total"], "owner_usd_per_w": E["owner_usd_per_w"]}
ov = "<script>window.EST = " + json.dumps(est, separators=(",", ":")) + ";</script>\n" + ov
title = "A data center in the sea, step by step in 3D"
desc = "Turn, zoom and step through the Lingang offshore data center off Shanghai: the cylinder, the piles, the one-piece lift, the cables, the cooling, the service boat and the cost. In English, Chinese, Vietnamese, Ukrainian and Russian."
url = o.url or ""
head = (f'<title>{title}</title>\n<meta name="description" content="{desc}">\n<meta property="og:type" content="website">\n<meta property="og:title" content="{title}">\n'
        f'<meta property="og:description" content="{desc}">\n<meta property="og:image" content="{url}og.jpg">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="627">\n'
        + (f'<meta property="og:url" content="{url}">\n' if url else "") + '<meta name="twitter:card" content="summary_large_image">\n<link rel="icon" href="data:,">')
assert "<title>Sequence</title>" in html; html = html.replace("<title>Sequence</title>", head, 1)
k = html.rindex("</body>"); html = html[:k] + ov + "\n" + html[k:]
(out / "index.html").write_text(html, encoding="utf-8")
(out / ".nojekyll").write_text("", encoding="utf-8")
for f in o.file:
    assert pathlib.Path(f).name in ov, f"the overlay has no link to {pathlib.Path(f).name}"; shutil.copy(f, out / pathlib.Path(f).name)
if o.og:
    im = Image.open(o.og).convert("RGB"); r = max(1200 / im.width, 627 / im.height); im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x0, y0 = (im.width - 1200) // 2, (im.height - 627) // 2; im.crop((x0, y0, x0 + 1200, y0 + 627)).save(out / "og.jpg", quality=90)
print("site", out, round(sum(f.stat().st_size for f in out.rglob("*") if f.is_file()) / 1e6, 1), "MB")
