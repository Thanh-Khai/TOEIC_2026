"""Đọc mọi file trong inbox/ (docx, pdf, txt, md) và tạo data/vocab.json."""
import hashlib, json, re, subprocess, datetime, sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INBOX, OUT = ROOT / "inbox", ROOT / "data" / "vocab.json"

def read(p: Path) -> str:
    ext = p.suffix.lower()
    if ext == ".docx":
        from docx import Document
        d = Document(str(p))
        lines = [para.text for para in d.paragraphs]
        for t in d.tables:
            for r in t.rows:
                cells = [c.text.strip() for c in r.cells]
                if len(cells) >= 2 and cells[0] and cells[1]:
                    lines.append(f"{cells[0]}: {cells[1]}")
        return "\n".join(lines)
    if ext == ".pdf":
        return subprocess.run(["pdftotext", "-layout", str(p), "-"],
                              capture_output=True, text=True, encoding="utf-8", check=True).stdout
    if ext in (".txt", ".md"):
        return p.read_text(encoding="utf-8")
    return ""

def parse(text: str, deck: str):
    items, seen = [], set()
    for line in text.splitlines():
        l = re.sub(r"\*\*", "", line)
        l = re.sub(r"^\s*[-•·]\s*", "", l)
        l = re.sub(r"(\w)_(\w)", r"\1 \2", l).strip()
        if not l:
            continue
        i = l.find(":")
        if 0 < i < len(l) - 1 and l[i + 1:].strip():
            t, m = l[:i].strip(), l[i + 1:].strip()
            key = t.lower()
            if key in seen:
                continue
            seen.add(key)
            items.append({"id": hashlib.sha1(f"{deck}|{key}".encode()).hexdigest()[:10],
                          "t": t, "m": m, "ex": []})
        elif items:
            items[-1]["ex"].append(l)
    return items

def main():
    INBOX.mkdir(parents=True, exist_ok=True)
    decks = []
    for p in sorted(INBOX.iterdir()):
        if p.name.startswith(".") or p.suffix.lower() not in (".docx", ".pdf", ".txt", ".md"):
            continue
        items = parse(read(p), p.stem)
        print(f"{p.name}: {len(items)} mục")
        if items:
            decks.append({"name": p.stem, "items": items})
    decks.sort(key=lambda d: d["name"], reverse=True)  # bộ mới nhất lên đầu
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps({"updated": datetime.date.today().isoformat(), "decks": decks},
                              ensure_ascii=False, indent=1), encoding="utf-8")

if __name__ == "__main__":
    main()
