"""Puts the fit-out of the cylinder into the page: three models (web/models/inside_*.glb) and the code that stands them in the scene (web/inside.js).
build_site.py calls it for every build. On its own it updates a page that is already built; a second run replaces the first.

python tools/add_inside.py docs/index.html"""
import base64, pathlib, re, sys
WEB = pathlib.Path(__file__).resolve().parent.parent / "web"
A, B = "/* fit-out: start */", "/* fit-out: end */"
READY = "  S.onReady = () => { if (S.models && S.models.unit) start(); };"          # the code goes before this line of the scene
CALL, CALLED = "() => { attachGLB(); attachVessels();", "() => { attachGLB(); attachInside(); attachVessels();"


def add(html):
    html = re.sub(re.escape(A) + ".*?" + re.escape(B) + "(\r?\n)?", "", html, flags=re.S).replace(CALLED, CALL)
    models = "".join(f'"{f.stem}": "{base64.b64encode(f.read_bytes()).decode()}", ' for f in sorted((WEB / "models").glob("inside_*.glb"))); code = (WEB / "inside.js").read_text(encoding="utf-8"); nl = "\r\n" if "\r\n" in html else "\n"
    for old, new in (("window.GLB = {", "window.GLB = {" + A + models + B), (READY, (A + "\n" + code + B + "\n").replace("\n", nl) + READY), (CALL, CALLED)):
        assert html.count(old) == 1, f"the page has {html.count(old)} places like {old[:60]!r}, one is needed"; html = html.replace(old, new)
    return html


if __name__ == "__main__":
    p = pathlib.Path(sys.argv[1]); old = p.read_bytes(); new = add(old.decode("utf-8")).encode("utf-8"); p.write_bytes(new); print(p, "was", round(len(old) / 1e6, 2), "MB, now", round(len(new) / 1e6, 2), "MB")          # bytes: the line ends of the page stay as they are
