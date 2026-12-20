"""Completa los números de página de la tabla de contenidos: lee cada PDF ya generado,
busca en qué página aparece cada título numerado y escribe el número en el HTML.
Después hay que volver a correr render.js."""
import glob, os, re, subprocess, html as H
BASE = os.path.dirname(os.path.abspath(__file__))
def norm(s): return re.sub(r"[\W_]+", "", s, flags=re.U).lower()
for hp in glob.glob(os.path.join(BASE, "html", "*.html")):
    src = open(hp, encoding="utf-8").read()
    ents = re.findall(r'<span class="n">([\d.]+)</span><span class="t">(.*?)</span><span class="p" data-k="(t\d+)">\d*</span>', src)
    if not ents: continue
    pdf = os.path.join(BASE, "..", os.path.basename(hp)[:-5] + ".pdf")
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
    pages = [norm(subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), pdf, "-"], capture_output=True, text=True).stdout) for i in range(1, n + 1)]
    start = 2  # después de portada y tabla de contenidos
    for num, t, k in ents:
        key = norm(num + H.unescape(t))
        pg = next((i + 1 for i in range(start, n) if key in pages[i]), None)
        if pg is None:
            key2 = norm(H.unescape(t))[:40]
            pg = next((i + 1 for i in range(start, n) if key2 in pages[i]), "")
        if pg != "": start = pg - 1
        src = re.sub(rf'(<span class="p" data-k="{k}">)\d*(</span>)', rf"\g<1>{pg}\g<2>", src)
    open(hp, "w", encoding="utf-8").write(src)
    print("índice:", os.path.basename(hp))
