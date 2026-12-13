#!/usr/bin/env python3
"""clip_vertical.py — potong long video jadi clip vertikal 9:16 (1080x1920).

OpusClip-style: pilih 1 momen kuat dari long video, crop tengah vertikal,
scale ke 1080x1920, saturasi/kontras naik dikit, unsharp, 30fps.
Pola crop + filter diambil dari workflow clipper a bounty platform yang terbukti
(gta6-clipper-01: crop=405:720:437:0, scale=1080:1920, eq, unsharp).

Hanya butuh ffmpeg + ffprobe di PATH. Tanpa API key, tanpa akun pihak ketiga.
Semua path dari argumen — tidak ada path user yang di-hardcode.

Contoh:
  python3 clip_vertical.py --input long.mp4 --start 48.6 --end 51.1 --out clip.mp4
  python3 clip_vertical.py --input long.mp4 --start 10 --end 25 --out clip.mp4 \\
      --caption "JANGAN LEWATKAN INI" --focus 0.5
"""
import argparse
import subprocess
import sys


def probe(path):
    """Ambil lebar/tinggi/durasi video sumber via ffprobe. Return dict atau None."""
    cmd = [
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1", path,
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        return None
    out = {}
    for line in r.stdout.splitlines():
        if "=" in line:
            k, v = line.split("=", 1)
            out[k.strip()] = v.strip()
    return out


def build_cmd(args, w, h):
    """Bangun perintah ffmpeg. Crop 9:16 dari sumber, fokus horizontal 0..1."""
    # Lebar crop 9:16 dari tinggi sumber; x digeser sesuai focus (0=kiri, 1=kanan).
    crop_w = int(h * 9 / 16)
    crop_w = min(crop_w, w)
    crop_w -= crop_w % 2  # genap (syarat x264)
    max_x = w - crop_w
    crop_x = int(max_x * args.focus)
    crop_x -= crop_x % 2
    font = args.font
    vf = (
        f"setpts=PTS-STARTPTS,"
        f"crop={crop_w}:{h}:{crop_x}:0,scale=1080:1920,"
        f"eq=saturation=1.15:contrast=1.05,unsharp=5:5:0.6:5:5:0.0,"
        f"fps=30,format=yuv420p"
    )
    if args.caption:
        safe = args.caption.replace("'", "").replace(":", "\\:")
        vf += (
            f",drawtext=fontfile={font}:text='{safe}':fontsize=84:"
            f"fontcolor=white:borderw=4:bordercolor=black:"
            f"box=1:boxcolor=black@0.55:boxborderw=24:"
            f"x=(w-text_w)/2:y=h*0.38"
        )
    # -ss sebelum -i: audio + video sama-sama mulai di --start.
    cmd = [
        "ffmpeg", "-y", "-v", "error", "-ss", str(args.start), "-i", args.input,
        "-vf", vf,
        "-c:v", "libx264", "-preset", "medium", "-crf", "20",
        "-r", "30", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "128k",
        "-movflags", "+faststart",
        "-t", str(round(args.end - args.start, 3)),
        args.out,
    ]
    return cmd


def main():
    p = argparse.ArgumentParser(
        description="Potong long video jadi clip vertikal 1080x1920 (Shorts)."
    )
    p.add_argument("--input", required=True, help="file video sumber (long video)")
    p.add_argument("--start", type=float, required=True, help="detik mulai (mis. 48.6)")
    p.add_argument("--end", type=float, required=True, help="detik selesai (mis. 51.1)")
    p.add_argument("--out", required=True, help="file output .mp4")
    p.add_argument("--focus", type=float, default=0.5,
                   help="fokus horizontal crop 0..1 (0=kiri, 0.5=tengah, 1=kanan)")
    p.add_argument("--caption", default="",
                   help="teks di layar (opsional, tanpa tanda petik)")
    p.add_argument("--font", default="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                   help="path font TTF untuk caption")
    args = p.parse_args()

    if args.end <= args.start:
        print("FAIL: --end harus lebih besar dari --start", file=sys.stderr)
        return 2
    if not 0.0 <= args.focus <= 1.0:
        print("FAIL: --focus harus 0..1", file=sys.stderr)
        return 2
    if args.end - args.start > 60:
        print("PERINGATAN: durasi > 60 detik — bukan Short lagi", file=sys.stderr)

    info = probe(args.input)
    if info is None or "width" not in info:
        print(f"FAIL: tidak bisa membaca video {args.input}", file=sys.stderr)
        return 2
    w, h = int(info["width"]), int(info["height"])
    print(f"Sumber: {w}x{h}, durasi {info.get('duration', '?')} dtk")
    print(f"Potong {args.start}-{args.end} dtk -> {args.out}")

    cmd = build_cmd(args, w, h)
    r = subprocess.run(cmd)
    if r.returncode != 0:
        print("FAIL: ffmpeg gagal", file=sys.stderr)
        return 1
    print(f"SELESAI: {args.out} ({round(args.end - args.start, 1)} detik, 1080x1920)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
