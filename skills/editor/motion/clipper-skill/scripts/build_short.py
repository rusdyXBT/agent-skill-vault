#!/usr/bin/env python3
"""build_short.py — rakit Short vertikal 1080x1920 dari plan JSON.

Pola rakitan diambil dari workflow clipper a bounty platform yang terbukti
(gta6-clipper-01 build_clip.sh / build_clip_v2.sh):
  tiap segmen: trim -> crop 9:16 tengah -> scale 1080:1920
  -> eq saturation 1.15 contrast 1.05 -> unsharp -> fps 30
  lalu concat, drawtext per segmen, audio per segmen + voice di-mix
  (volume musik turun saat pitch).

Plan JSON:
{
  "segments": [
    {"src": "a.mp4", "start": 71.6, "end": 73.6},
    {"src": "b.mp4", "start": 48.6, "end": 51.1}
  ],
  "texts": [
    {"text": "THIS IS GTA 6.", "start": 0, "end": 2, "size": 120, "y": 0.38},
    {"text": "WITH AI", "start": 12, "end": 18, "size": 110, "y": 0.44, "color": "0xFFD500"}
  ],
  "voice": "voice.mp3",            // opsional
  "voice_delay_ms": 12300,        // opsional, detik mulai voice
  "pitch": {"start": 12, "end": 24, "duck": 0.28}  // opsional, volume musik turun
}

Semua path relatif terhadap folder plan (atau absolut). Tidak ada path
user yang di-hardcode. Hanya butuh ffmpeg + ffprobe di PATH.

Contoh:
  python3 build_short.py --plan plan.json --out short.mp4
"""
import argparse
import json
import os
import subprocess
import sys

FONT_DEFAULT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def probe_wh(path):
    cmd = ["ffprobe", "-v", "error", "-select_streams", "v:0",
           "-show_entries", "stream=width,height",
           "-of", "default=noprint_wrappers=1", path]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        return None
    out = {}
    for line in r.stdout.splitlines():
        if "=" in line:
            k, v = line.split("=", 1)
            out[k.strip()] = v.strip()
    return (int(out["width"]), int(out["height"])) if "width" in out else None


def seg_filter(idx, w, h):
    crop_w = int(h * 9 / 16)
    crop_w = min(crop_w, w)
    crop_w -= crop_w % 2
    crop_x = (w - crop_w) // 2
    crop_x -= crop_x % 2
    return (
        f"crop={crop_w}:{h}:{crop_x}:0,scale=1080:1920,"
        f"eq=saturation=1.15:contrast=1.05,unsharp=5:5:0.6:5:5:0.0,"
        f"fps=30,format=yuv420p"
    )


def build(plan_path, out_path, font):
    with open(plan_path) as f:
        plan = json.load(f)
    base = os.path.dirname(os.path.abspath(plan_path))
    segments = plan.get("segments", [])
    if not segments:
        print("FAIL: plan tidak punya segments", file=sys.stderr)
        return 2
    texts = plan.get("texts", [])
    voice = plan.get("voice")
    voice_delay = int(plan.get("voice_delay_ms", 0))
    pitch = plan.get("pitch") or {}

    # Input: satu -i per file sumber unik + voice.
    srcs, src_index = [], {}
    for s in segments:
        p = s["src"] if os.path.isabs(s["src"]) else os.path.join(base, s["src"])
        if p not in src_index:
            src_index[p] = len(srcs)
            srcs.append(p)
    inputs = []
    for p in srcs:
        inputs += ["-i", p]
    voice_idx = None
    if voice:
        vp = voice if os.path.isabs(voice) else os.path.join(base, voice)
        if not os.path.exists(vp):
            print(f"FAIL: voice tidak ditemukan: {vp}", file=sys.stderr)
            return 2
        voice_idx = len(srcs)
        inputs += ["-i", vp]

    # Periksa tiap sumber bisa dibaca.
    wh_cache = {}
    for p in srcs:
        wh = probe_wh(p)
        if wh is None:
            print(f"FAIL: tidak bisa membaca video {p}", file=sys.stderr)
            return 2
        wh_cache[p] = wh

    fc = []
    vlabels, alabels = [], []
    total = 0.0
    for i, s in enumerate(segments):
        p = s["src"] if os.path.isabs(s["src"]) else os.path.join(base, s["src"])
        si = src_index[p]
        w, h = wh_cache[p]
        fc.append(
            f"[{si}:v]trim=start={s['start']}:end={s['end']},"
            f"setpts=PTS-STARTPTS,{seg_filter(i, w, h)}[v{i}]"
        )
        fc.append(
            f"[{si}:a]atrim=start={s['start']}:end={s['end']},"
            f"asetpts=PTS-STARTPTS[a{i}]"
        )
        vlabels.append(f"[v{i}]")
        alabels.append(f"[a{i}]")
        total += s["end"] - s["start"]
    n = len(segments)
    fc.append(f"{''.join(vlabels)}concat=n={n}:v=1:a=0[vcat]")
    fc.append(f"{''.join(alabels)}concat=n={n}:v=0:a=1[acat]")

    # Teks di layar, berurutan.
    cur = "[vcat]"
    for j, t in enumerate(texts):
        size = t.get("size", 84)
        y = t.get("y", 0.38)
        color = t.get("color", "white")
        safe = t["text"].replace("'", "").replace(":", "\\:")
        fc.append(
            f"{cur}drawtext=fontfile={font}:text='{safe}':fontsize={size}:"
            f"fontcolor={color}:borderw=4:bordercolor=black:"
            f"box=1:boxcolor=black@0.55:boxborderw=24:"
            f"x=(w-text_w)/2:y=h*{y}:"
            f"enable='between(t,{t['start']},{t['end']})'[t{j}]"
        )
        cur = f"[t{j}]"
    vout = cur

    # Audio: duck saat pitch, lalu mix voice.
    aout = "[acat]"
    if pitch:
        ps, pe = pitch.get("start", 0), pitch.get("end", 0)
        duck = pitch.get("duck", 0.28)
        fc.append(
            f"[acat]volume='if(between(t,{ps},{pe}),{duck},1)':eval=frame[amain]"
        )
        aout = "[amain]"
    if voice_idx is not None:
        fc.append(f"[{voice_idx}:a]adelay={voice_delay}|{voice_delay}[avoice]")
        fc.append(
            f"{aout}[avoice]amix=inputs=2:duration=first:"
            f"dropout_transition=0[aout]"
        )
        aout = "[aout]"

    filter_complex = ";".join(fc)
    cmd = (
        ["ffmpeg", "-y", "-v", "error"] + inputs +
        ["-filter_complex", filter_complex,
         "-map", vout, "-map", aout,
         "-c:v", "libx264", "-preset", "medium", "-crf", "20",
         "-r", "30", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "128k",
         "-movflags", "+faststart",
         "-t", str(round(total, 3)), out_path]
    )
    print(f"Segmen: {n}, total {round(total, 1)} detik -> {out_path}")
    r = subprocess.run(cmd)
    if r.returncode != 0:
        print("FAIL: ffmpeg gagal", file=sys.stderr)
        return 1
    print(f"SELESAI: {out_path}")
    return 0


def main():
    p = argparse.ArgumentParser(
        description="Rakit Short vertikal 1080x1920 dari plan JSON.")
    p.add_argument("--plan", required=True, help="file plan JSON")
    p.add_argument("--out", required=True, help="file output .mp4")
    p.add_argument("--font", default=FONT_DEFAULT,
                   help="path font TTF untuk teks layar")
    args = p.parse_args()
    return build(args.plan, args.out, args.font)


if __name__ == "__main__":
    sys.exit(main())
