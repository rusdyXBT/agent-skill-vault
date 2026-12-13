#!/usr/bin/env python3
"""verify_clip.py — verify hasil video sebelum upload/submit.

Cek: file ada, stream video 1080x1920, fps ~30, durasi <= batas Short,
stream audio ada, moov faststart (moov sebelum mdat), ukuran wajar.
Exit 0 = PASS semua, 1 = ada FAIL. Jangan upload kalau ada FAIL.

Contoh:
  python3 verify_clip.py short.mp4
  python3 verify_clip.py short.mp4 --max-duration 60 --max-mb 100
"""
import argparse
import json
import subprocess
import sys


def probe(path):
    cmd = ["ffprobe", "-v", "error", "-show_entries",
           "stream=codec_type,width,height,r_frame_rate",
           "-show_entries", "format=duration,size",
           "-of", "json", path]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        return None
    try:
        return json.loads(r.stdout)
    except json.JSONDecodeError:
        return None


def has_faststart(path):
    """moov harus muncul sebelum mdat (atau di awal file). Cek 2 MB pertama."""
    try:
        with open(path, "rb") as f:
            head = f.read(2 * 1024 * 1024)
    except OSError:
        return False
    moov = head.find(b"moov")
    mdat = head.find(b"mdat")
    if moov == -1:
        return False
    if mdat == -1:
        return True
    return moov < mdat


def main():
    p = argparse.ArgumentParser(
        description="Verify video Short sebelum upload (1080x1920, 30fps, audio, faststart).")
    p.add_argument("file", help="file video .mp4 yang dicek")
    p.add_argument("--max-duration", type=float, default=60,
                   help="durasi maksimal detik (default 60, Short)")
    p.add_argument("--max-mb", type=float, default=0,
                   help="ukuran maksimal MB (0 = tidak dicek)")
    args = p.parse_args()

    checks = []  # (nama, lolos, detail)
    info = probe(args.file)
    if info is None:
        print(f"FAIL: tidak bisa membaca {args.file}")
        return 1

    streams = info.get("streams", [])
    v = next((s for s in streams if s.get("codec_type") == "video"), None)
    a = next((s for s in streams if s.get("codec_type") == "audio"), None)
    fmt = info.get("format", {})
    dur = float(fmt.get("duration", 0) or 0)
    size_mb = float(fmt.get("size", 0) or 0) / (1024 * 1024)

    checks.append(("video ada", v is not None, v.get("codec_name", "-") if v else "-"))
    if v:
        w, h = v.get("width"), v.get("height")
        checks.append(("resolusi 1080x1920", (w, h) == (1080, 1920), f"{w}x{h}"))
        fps_s = v.get("r_frame_rate", "0/1")
        try:
            num, den = fps_s.split("/")
            fps = float(num) / float(den)
        except (ValueError, ZeroDivisionError):
            fps = 0.0
        checks.append(("fps 30", 29 <= fps <= 31, f"{fps:.1f}"))
    checks.append(("audio ada", a is not None, a.get("codec_name", "-") if a else "-"))
    checks.append(("durasi <= %.0f dtk" % args.max_duration,
                   0 < dur <= args.max_duration, f"{dur:.1f} dtk"))
    checks.append(("faststart (moov awal)", has_faststart(args.file), ""))
    if args.max_mb > 0:
        checks.append(("ukuran <= %.0f MB" % args.max_mb,
                       size_mb <= args.max_mb, f"{size_mb:.1f} MB"))
    else:
        checks.append(("ukuran", True, f"{size_mb:.1f} MB"))

    failed = 0
    for name, ok, detail in checks:
        mark = "PASS" if ok else "FAIL"
        print(f"[{mark}] {name} {detail}")
        if not ok:
            failed += 1
    if failed:
        print(f"HASIL: FAIL ({failed} cek gagal) — JANGAN upload")
        return 1
    print("HASIL: PASS — siap upload")
    return 0


if __name__ == "__main__":
    sys.exit(main())
