"""Checks of the page's text, without a browser:  python -m unittest tests.test_site"""
import json, pathlib, re, subprocess, sys, tempfile, unittest, zipfile
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
FILM = "https://youtu.be/yH6Sb2yTNLs"
VOID = {"meta", "link", "br", "img", "input", "hr", "path", "circle"}
read = lambda name: (ROOT / name).read_text(encoding="utf-8")
SHIPPED = read("docs/index.html").split("<script>window.EST = ", 1)[1].split("</script>\n", 1)[1]          # the overlay as it is in the page


class Links(HTMLParser):
    """Every link to `href`, with the tags, ids and classes around it."""
    def __init__(self, href): super().__init__(); self.href, self.stack, self.found = href, [], []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs); self.stack.append((tag, a.get("id"), (a.get("class") or "").split()))
        if tag == "a" and a.get("href") == self.href: self.found.append(list(self.stack))
        if tag in VOID: self.stack.pop()
    def handle_startendtag(self, tag, attrs): pass
    def handle_endtag(self, tag):
        while self.stack and self.stack.pop()[0] != tag: pass


def links(html, href):
    p = Links(href); p.feed(html); return p.found


def build(*args):
    """The overlay as tools/build_site.py writes it, from an empty scene page."""
    unread = re.search(r"UNREAD = (\[.*?\])", read("tools/build_site.py")).group(1)
    tex = ", ".join(f'"{k}": "data:image/jpeg;base64,AAAA"' for k in json.loads(unread))
    with tempfile.TemporaryDirectory() as d:
        d = pathlib.Path(d)
        (d / "page.html").write_text('<title>Sequence</title><script>window.FILES = {"tex": {' + tex + '}, "env": ""}</script><body></body>', encoding="utf-8")
        (d / "est.json").write_text('{"groups": {}, "total": [1, 2, 3], "owner_usd_per_w": 1}', encoding="utf-8")
        r = subprocess.run([sys.executable, str(ROOT / "tools/build_site.py"), "--page", str(d / "page.html"), "--out", str(d / "out"), "--estimate", str(d / "est.json"),
                            "--repo", "https://github.com/taiduc1302/lingang-3d", *args], capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        return (d / "out/index.html").read_text(encoding="utf-8").split("</script>\n", 1)[1].split("\n</body>")[0]


class FilmLink(unittest.TestCase):
    def test_welcome_card_shows_the_film_without_opening_anything(self):
        for name, html, href in (("web/overlay.html", read("web/overlay.html"), "__YT__"), ("docs/index.html", SHIPPED, FILM)):
            on_card = [s for s in links(html, href) if any(i == "xo-help" for _, i, _ in s)]
            shown = [s for s in on_card if not any(t == "details" or "wide" in c for t, _, c in s)]          # .wide is hidden on a phone
            self.assertEqual(len(shown), 1, f"{name}: film links on the card {len(on_card)}, in plain sight {len(shown)}")

    def test_a_build_without_options_gives_the_published_page(self):
        self.assertEqual(build(), SHIPPED.split("\n</body>")[0])

    def test_the_film_links_can_be_left_out(self):
        html = build("--yt", "")
        self.assertNotIn("youtu.be", html); self.assertNotIn("Watch the film", html); self.assertNotIn("__", re.sub(r"<script>.*", "", html, flags=re.S))

class Estimate(unittest.TestCase):
    def test_the_workbook_shows_its_numbers_without_a_recalculation(self):
        name = re.search(r'class="dl" href="([^"]+\.xlsx)"', SHIPPED).group(1)
        self.assertIn(f"docs/{name}", read("README.md")); self.assertIn(name, read("web/overlay.html"))
        with zipfile.ZipFile(ROOT / "docs" / name) as z:
            sheet = z.read("xl/worksheets/sheet1.xml").decode("utf-8")
            text = " ".join(z.read(n).decode("utf-8") for n in z.namelist())
        cells = {m[0]: m[1] for m in re.findall(r'<c r="(\w+)"[^>]*><f>[^<]*</f><v ?(?:/>|>([^<]*)</v>)', sheet)}
        self.assertEqual(len(cells), sheet.count("<f>")); self.assertEqual([k for k, v in cells.items() if not v], [])
        est = json.loads(read("docs/index.html").split("<script>window.EST = ", 1)[1].split(";</script>", 1)[0])
        for col, total in zip("JKL", est["total"]): self.assertAlmostEqual(float(cells[col + "20"]), total, places=2)
        self.assertNotRegex(text, r"[A-Za-z]:\\|[A-Za-z]:/(?!/)\w|/Users/|absPath|lastModifiedBy")


class Controls(unittest.TestCase):
    def test_moving_the_view_has_its_angle(self):
        """Right-drag and Shift + drag calculate with look.az. Behind a // comment it was never set, and one such drag emptied the picture until Reset."""
        lines = [line for line in read("docs/index.html").splitlines() if "look.az = az;" in line]
        self.assertEqual(len(lines), 1); self.assertNotIn("//", lines[0].split("look.az = az;")[0])


if __name__ == "__main__":
    unittest.main()
