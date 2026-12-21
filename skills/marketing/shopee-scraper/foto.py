#!/usr/bin/env python3
"""MODIFIKASI rusdyXBT: unduh SEMUA foto produk Shopee dari satu link.

Pakai:
  .venv/bin/python foto.py "<link shopee>" [folder output]

Link pendek s.shopee.co.id / link produk biasa dua-duanya bisa.
Hasil: foto utama + foto tiap variasi (JPEG) + data.json (nama, deskripsi,
variasi, toko) di folder output. Tanpa browser, captcha, login, API key.
"""
import json, re, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopee import api  # noqa: E402

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"

def ids(link):
    m = re.search(r"(?:product/|-i\.)(\d+)[./](\d+)", link)
    if m:
        return m.group(1), m.group(2)
    final = subprocess.run(
        ["curl", "-sL", "-o", "/dev/null", "-w", "%{url_effective}",
         "--max-time", "30", "-A", UA, link],
        capture_output=True, text=True).stdout
    m = re.search(r"(?:opaanlp|product)/(\d+)/(\d+)", final)
    if not m:
        raise SystemExit("ID toko/produk tidak ketemu dari link itu")
    return m.group(1), m.group(2)

def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    shop, item = ids(sys.argv[1])
    outdir = Path(sys.argv[2] if len(sys.argv) > 2 else f"foto-{item}")
    outdir.mkdir(parents=True, exist_ok=True)

    data = api.product_details("id", f"{shop}.{item}")
    (outdir / "data.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=2))
    print(data["name"])

    urls = list(data.get("images") or [])
    for var in data.get("variations") or []:
        for opt in var.get("options") or []:
            if opt.get("image") and opt["image"] not in urls:
                urls.append(opt["image"])
    print(f"foto: {len(urls)}")

    n = 0
    for u in urls:
        r = subprocess.run(["curl", "-sL", "--max-time", "30", "-A", UA, u],
                           capture_output=True)
        if r.stdout[:3] == b"\xff\xd8\xff" or r.stdout[:8] == b"\x89PNG\r\n\x1a\n":
            n += 1
            ext = "jpg" if r.stdout[:3] == b"\xff\xd8\xff" else "png"
            dest = outdir / f"foto-{n:02d}.{ext}"
            dest.write_bytes(r.stdout)
            print(f"{dest} ({len(r.stdout)} byte)")
    print(f"selesai: {n}/{len(urls)} foto + data.json di {outdir}")

if __name__ == "__main__":
    main()
