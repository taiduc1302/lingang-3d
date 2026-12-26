"""Stores the result of every formula in a workbook written by openpyxl, which leaves them empty.
python tools/store_values.py IN.xlsx OUT.xlsx
Phone and mail previews and Excel's Protected View do not calculate, so without stored results they show empty cells. Only the empty <v></v>
of a formula cell is filled; everything else in the file stays as it is, and Excel still recalculates on opening. The formulas may hold
numbers, + - * / and brackets, cells of the same sheet and SUM(A1:A9); anything else stops the script instead of storing a wrong number."""
import pathlib, re, sys, zipfile

CELL = re.compile(r'<c r="([A-Z]+[0-9]+)"([^>]*?)(?:/>|>(.*?)</c>)', re.S)
column = lambda s: sum((ord(ch) - 64) * 26 ** k for k, ch in enumerate(reversed(s)))


def results(xml):
    """{cell: number} for the formula cells of one sheet."""
    formula, number = {}, {}
    for ref, attrs, body in CELL.findall(xml):
        f = re.search(r"<f[^>]*>(.*?)</f>", body or "", re.S); v = re.search(r"<v>(.+?)</v>", body or "", re.S)
        if f: formula[ref] = f.group(1)
        elif v and ('t="' not in attrs or 't="n"' in attrs): number[ref] = float(v.group(1))

    def value(ref):
        if ref in formula and ref not in number: number[ref] = solve(ref, formula[ref])
        if ref not in number: raise SystemExit(f"{ref}: not a number")
        return number[ref]

    def solve(ref, text):
        def block(m):
            c0, r0, c1, r1 = m.groups()
            cells = [k for k in list(formula) + [k for k in number if k not in formula] for c, r in [re.fullmatch(r"([A-Z]+)([0-9]+)", k).groups()]
                     if column(c0) <= column(c) <= column(c1) and int(r0) <= int(r) <= int(r1)]
            return "(" + "+".join(repr(value(k)) for k in cells) + ")"
        plain = re.sub(r"SUM\(([A-Z]+)([0-9]+):([A-Z]+)([0-9]+)\)", block, text)
        plain = re.sub(r"\b[A-Z]+[0-9]+\b", lambda m: "(" + repr(value(m.group(0))) + ")", plain)
        if not re.fullmatch(r"[0-9.e+\-*/() ]+", plain): raise SystemExit(f"{ref}: cannot calculate ={text}")
        return float(eval(plain, {"__builtins__": {}}))
    return {ref: value(ref) for ref in formula}


def main(source, target):
    if pathlib.Path(target).exists(): raise SystemExit(f"{target} exists already; a published version is not overwritten")
    stored, parts = 0, []
    with zipfile.ZipFile(source) as a:
        for info in a.infolist():
            data = a.read(info)
            if info.filename.startswith("xl/worksheets/sheet"):
                xml = data.decode("utf-8")
                for ref, x in results(xml).items():
                    xml, n = re.subn(r'(<c r="%s"[^>]*><f>[^<]*</f>)<v ?(?:/>|></v>)' % ref, lambda m: f"{m.group(1)}<v>{x!r}</v>", xml)
                    if n != 1: raise SystemExit(f"{ref}: no empty result to fill")
                    stored += 1
                data = xml.encode("utf-8")
            parts.append((info, data))
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as b:
        for info, data in parts: b.writestr(info, data)
    print(target, "stored results:", stored)


if __name__ == "__main__":
    main(*sys.argv[1:])
