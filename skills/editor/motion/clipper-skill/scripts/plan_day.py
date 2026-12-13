#!/usr/bin/env python3
"""plan_day.py — rencana harian 3 episode video anak (1 arc cerita).

3 video/hari, upload jam beda minimal 5 jam (contoh 07:00, 12:00, 17:00 WIB),
satu arc: Episode 1 setup -> Episode 2 konflik -> Episode 3 resolusi.
Output: file markdown rencana (berdasar templates/rencana-harian.md).

Contoh:
  python3 plan_day.py --tema "Kiko si Kucing" --tanggal 2026-11-22
  python3 plan_day.py --tema "Bobo si Beruang" --tanggal 2026-11-22 \\
      --jam 08:00,13:00,18:00 --out rencana-bobo.md
"""
import argparse
import sys
from datetime import datetime


def parse_jam(s):
    parts = [x.strip() for x in s.split(",")]
    if len(parts) != 3:
        raise ValueError("harus 3 jam, pisah koma (mis. 07:00,12:00,17:00)")
    mins = []
    for x in parts:
        h, m = x.split(":")
        mins.append(int(h) * 60 + int(m))
    for a, b in zip(mins, mins[1:]):
        if b - a < 300:
            raise ValueError("jarak antar jam upload minimal 5 jam (300 menit)")
    return parts


def main():
    p = argparse.ArgumentParser(
        description="Buat rencana harian 3 episode video anak (1 arc).")
    p.add_argument("--tema", required=True,
                   help='tema/karakter hari ini (mis. "Kiko si Kucing")')
    p.add_argument("--tanggal", default=datetime.now().strftime("%Y-%m-%d"),
                   help="tanggal rencana (YYYY-MM-DD, default hari ini)")
    p.add_argument("--jam", default="07:00,12:00,17:00",
                   help="3 jam upload, pisah koma, jarak >= 5 jam (default 07:00,12:00,17:00)")
    p.add_argument("--out", default="",
                   help="file output .md (default rencana-<tanggal>.md)")
    args = p.parse_args()

    try:
        jam = parse_jam(args.jam)
    except ValueError as e:
        print(f"FAIL: {e}", file=sys.stderr)
        return 2

    out = args.out or f"rencana-{args.tanggal}.md"
    eps = [
        ("Episode 1 — SETUP", jam[0],
         "Kenalkan karakter + dunia. Masalah kecil muncul di akhir.",
         "Karakter melakukan hal biasa, lalu ada yang aneh/lucu terjadi."),
        ("Episode 2 — KONFLIK", jam[1],
         "Masalah membesar. Karakter coba 2 cara, dua-duanya gagal lucu.",
         "Usaha gagal yang lucu, masalah makin runyam, cliffhanger kecil."),
        ("Episode 3 — RESOLUSI", jam[2],
         "Karakter menemukan cara ketiga (pintar/baik hati). Masalah selesai.",
         "Punchline + pelajaran kecil (berbagi, sabar, berani)."),
    ]
    lines = [
        f"# Rencana Harian — {args.tema} — {args.tanggal}",
        "",
        f"Tema: {args.tema} | Tanggal: {args.tanggal}",
        "Aturan: 3 video, jarak upload >= 5 jam, 1 arc (setup -> konflik -> resolusi).",
        "Penonton: anak-anak — bahasa sederhana, visual cerah, humor ringan,",
        "tanpa kekerasan/kata kasar, efek RINGAN.",
        "",
        "## Jadwal upload",
        "",
    ]
    for i, (judul, j, _, _) in enumerate(eps, 1):
        lines.append(f"- Ep{i}: {j} WIB — {judul}")
    lines += ["", "## Episode", ""]
    for i, (judul, j, tugas, isi) in enumerate(eps, 1):
        lines += [
            f"### {judul} (upload {j} WIB)",
            "",
            f"- Tugas arc: {tugas}",
            f"- Isi: {isi}",
            "- Hook 0-3 dtk: _isi di sini_",
            "- Adegan: _isi di sini_",
            "- Punchline: _isi di sini_",
            "- Durasi target: 30-60 detik",
            "- Judul: " + args.tema + f" (Bagian {i}/3)",
            "",
        ]
    lines += [
        "## Checklist sebelum upload (tiap episode)",
        "",
        "- [ ] Karakter konsisten (nama/warna/ciri sama seperti templates/karakter.md)",
        "- [ ] Hook 3 detik pertama sudah aksi/hal menarik",
        "- [ ] Bahasa sederhana, tanpa kata kasar",
        "- [ ] verify_clip.py PASS (1080x1920, <= 60 dtk, audio ada)",
        "- [ ] Judul + deskripsi + hashtag sudah diisi (templates/upload-checklist.md)",
        "- [ ] Video public",
        "",
    ]
    with open(out, "w") as f:
        f.write("\n".join(lines))
    print(f"SELESAI: {out}")
    print(f"Arc: {args.tema} — Ep1 {jam[0]} / Ep2 {jam[1]} / Ep3 {jam[2]} WIB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
