#!/usr/bin/env python3
"""clipper-skill-selector.py — PILIH OTOMATIS skill 20 repo yang KEPAKE per tipe video.

Kenapa tool ini ada (21 Nov 2026): 64-tool-selector HANYA milih submit-tools
(106). Skill clipper (20 repo) dipilih MANUAL — dan hasilnya: video GTA 6
kehilangan WhisperX (subtitle), librosa (beat-sync), Remotion (teks animasi)
karena ketiganya dikira "opsional". Milo v1/v2/v3 gagal karena animasi
dibangun dari foto/SVG, bukan 3D beneran. Tool ini bikin pemilihan skill
OTOMATIS: kasih tipe video, tool yang tentuin skill wajibnya. JANGAN build
video tanpa jalanin tool ini dulu.

Pakai:
    python3 clipper-skill-selector.py clip
    python3 clipper-skill-selector.py animasi-2d
    python3 clipper-skill-selector.py animasi-3d
    python3 clipper-skill-selector.py --check clip   (cek mana yang sudah ter-install)
    python3 clipper-skill-selector.py --help
Keluar: daftar skill WAJIB + perintah install + ceklist. Exit 0 kalau semua
WAJIB sudah ter-install (mode --check), exit 1 kalau ada yang belum.

FIX 2026-11-21: `clip --check` gagal di system python3 kalau librosa /
WhisperX tidak bisa di-import di sana. Sekarang cek import-nya otomatis
coba venv clipper dulu (~/workspace/tools/clipper-venv/bin/python, lalu
./clipper-venv/bin/python relatif ke skill ini) sebelum menyatakan
BELUM — dan kalau di venv pun tidak ada, perintah install persisnya
dicetak dan exit tetap 1 (jangan lolos diam-diam).
"""
import os
import shutil
import subprocess
import sys

SKILLS = {
    1: ("motion-design-skill", "LottieFiles/motion-design-skill",
        "Timing/easing, 12 prinsip Disney", "git clone --depth 1 https://github.com/LottieFiles/motion-design-skill.git"),
    2: ("Motion", "motiondivision/motion",
        "Gerakan pegas + transisi layar", "npm install motion"),
    3: ("Remotion Skills", "remotion-dev/skills",
        "Skill resmi buat video Remotion", "git clone --depth 1 https://github.com/remotion-dev/skills.git"),
    4: ("hairline", "lucasmarkes/hairline",
        "Ide/SVG jadi garis sketsa bergerak", "git clone --depth 1 https://github.com/lucasmarkes/hairline.git"),
    5: ("anatomy", "wheresryan22/anatomy",
        "Mesin jadi ilustrasi 3D", "git clone --depth 1 https://github.com/wheresryan22/anatomy.git"),
    6: ("anatomy-reveal", "annnguyentt/anatomy-reveal-skill",
        "Diagram perakitan produk + video", "git clone --depth 1 https://github.com/annnguyentt/anatomy-reveal-skill.git"),
    7: ("Blender", "blender/blender",
        "Rigging 3D + animasi karakter (SATU-SATUNYA jalan 3D di sini)",
        "curl -sL -o blender.tar.xz https://download.blender.org/release/Blender4.2/blender-4.2.0-linux-x64.tar.xz && tar -xJf blender.tar.xz -C ~/workspace/tools/blender --strip-components=1"),
    8: ("Three.js", "mrdoob/three.js",
        "Adegan 3D WebGL — JANGAN DIPAKAI di sini (WebGL ga jalan headless)", "JANGAN INSTALL"),
    9: ("react-three-rapier", "pmndrs/react-three-rapier",
        "Fisika 3D — JANGAN DIPAKAI di sini (butuh WebGL)", "JANGAN INSTALL"),
    10: ("react-postprocessing", "pmndrs/react-postprocessing",
        "Blur cahaya/bokeh 3D — JANGAN DIPAKAI di sini (butuh WebGL)", "JANGAN INSTALL"),
    11: ("three.quarks", "Alchemist0823/three.quarks",
        "Partikel 3D — JANGAN DIPAKAI di sini (butuh WebGL)", "JANGAN INSTALL"),
    12: ("Tweakpane", "cocopon/tweakpane",
        "Panel tuning parameter live", "npm install tweakpane"),
    13: ("GSAP", "greensock/GSAP",
        "Timeline animasi web", "npm install gsap"),
    14: ("Remotion", "remotion-dev/remotion",
        "Mesin video via kode React (teks animasi di clip)", "npm install remotion @remotion/cli"),
    15: ("Manim", "ManimCommunity/manim",
        "Animasi edukasi (angka/huruf bergerak)", "pip install manim"),
    16: ("Lottie", "airbnb/lottie-web",
        "Animasi vektor ringan (JSON)", "npm install lottie-web"),
    17: ("Openverse API", "api.openverse.org/v1/",
        "Musik + SFX gratis, tanpa API key", "curl 'https://api.openverse.org/v1/audio/?q=happy&license_type=commercial&page_size=5'"),
    18: ("librosa", "librosa/librosa",
        "Deteksi beat lagu, sinkron gerakan ke musik", "pip install librosa"),
    19: ("WhisperX", "m-bain/whisperX",
        "Timing subtitle otomatis", "pip install whisperx"),
    20: ("FFmpeg", "FFmpeg/FFmpeg",
        "Export + konversi video/audio", "sudo apt install -y ffmpeg"),
}

# skill WAJIB per tipe video (nomor dari tabel 20 repo)
REQUIRED = {
    "clip": [1, 14, 17, 18, 19, 20],
    "animasi-2d": [1, 13, 14, 16, 17, 18, 20],
    "animasi-3d": [1, 7, 17, 18, 20],
}
FORBIDDEN = {
    "clip": [7, 8, 9, 10, 11, 15],
    "animasi-2d": [7, 8, 9, 10, 11],
    "animasi-3d": [8, 9, 10, 11, 13, 16],
}
DESCRIBE = {
    "clip": "Clip — edit footage jadi Short vertikal (misal bounty clipper)",
    "animasi-2d": "Animasi 2D — karakter digambar, tiap bagian gerak sendiri",
    "animasi-3d": "Animasi 3D — karakter 3D gaya Pixar (Blender)",
}

CHECK_CMDS = {
    7: ["~/workspace/tools/blender/blender", "--version"],
    13: None, 14: None, 16: None, 18: ["python3", "-c", "import librosa"],
    19: ["python3", "-c", "import whisperx"],
    20: ["ffmpeg", "-version"],
}

# Modul Python yang dicek lewat import (nomor skill -> nama modul).
IMPORT_MODULES = {18: "librosa", 19: "whisperx"}


def venv_pythons():
    """Kandidat python venv clipper, yang ada saja: (1) venv tools,
    (2) ./clipper-venv/bin/python relatif ke skill ini (tempat script
    ini berada). Kembalikan list path yang executable."""
    cands = [os.path.expanduser("~/workspace/tools/clipper-venv/bin/python")]
    skill_root = os.path.dirname(
        os.path.dirname(os.path.abspath(__file__)))
    cands.append(os.path.join(skill_root, "clipper-venv", "bin", "python"))
    out = []
    for cand in cands:
        if (os.path.isfile(cand) and os.access(cand, os.X_OK)
                and cand not in out):
            out.append(cand)
    return out


def try_import(python, module):
    """True kalau `python -c "import <module>"` exit 0."""
    try:
        r = subprocess.run([python, "-c", f"import {module}"],
                           capture_output=True, timeout=60)
        return r.returncode == 0
    except Exception:
        return False


# Jejak cek import terakhir, untuk pesan FIX: nomor skill ->
# {"system": bool, "venvs": [path venv yang dicoba], "venv_ok": bool}.
IMPORT_TRACE = {}


def check_skill(num):
    """True kalau skill sudah ter-install (cek kasar, bukan jaminan penuh)."""
    if num == 1:
        return shutil.which("git") is not None  # file teks, dibaca manual
    if num == 17:
        return True  # API publik, tanpa install
    if num in IMPORT_MODULES:
        # Import di system python3 dulu; kalau gagal, coba tiap venv
        # clipper sebelum menyatakan BELUM (fix 2026-11-21).
        module = IMPORT_MODULES[num]
        system_ok = try_import("python3", module)
        venvs = venv_pythons()
        venv_ok = False
        if not system_ok:
            for venv in venvs:
                if try_import(venv, module):
                    venv_ok = True
                    break
        IMPORT_TRACE[num] = {"system": system_ok, "venvs": venvs,
                             "venv_ok": venv_ok}
        return system_ok or venv_ok
    cmd = CHECK_CMDS.get(num)
    if cmd is None:
        return None  # tidak bisa dicek otomatis (npm lib) — anggap belum dicek
    # Perintah cek boleh memakai ~ (mis. path Blender) — expand dulu,
    # subprocess tidak meng-expand-nya sendiri (fix 2026-11-21: tanpa
    # ini Blender selalu dilaporkan BELUM padahal sudah ter-install).
    cmd = [os.path.expanduser(c) for c in cmd]
    try:
        r = subprocess.run(cmd, capture_output=True, timeout=30)
        return r.returncode == 0
    except Exception:
        return False


def install_fix_lines(missing):
    """Perintah install persis untuk skill import yang masih hilang
    (librosa / WhisperX): pakai python venv yang ada, atau buat venv
    dulu kalau belum ada sama sekali."""
    lines = []
    venvs = venv_pythons()
    if venvs:
        target = venvs[0]
    else:
        target = os.path.expanduser(
            "~/workspace/tools/clipper-venv/bin/python")
        lines.append("python3 -m venv ~/workspace/tools/clipper-venv")
    for num in missing:
        module = IMPORT_MODULES.get(num)
        if module:
            lines.append(f"{target} -m pip install {module}")
    return lines

def main():
    args = [a for a in sys.argv[1:] if a != "--check"]
    check = "--check" in sys.argv[1:]
    if not args or args[0] in ("--help", "-h"):
        print("Pakai: clipper-skill-selector.py <clip|animasi-2d|animasi-3d> [--check]")
        print("  clip        = edit footage jadi Short (bounty clipper)")
        print("  animasi-2d  = karakter digambar, gerak 2D")
        print("  animasi-3d  = karakter 3D gaya Pixar (Blender)")
        print("  --check     = cek mana skill wajib yang sudah ter-install")
        return 0
    vtype = args[0]
    if vtype not in REQUIRED:
        print(f"FAIL: tipe '{vtype}' tidak dikenal. Pilih: clip | animasi-2d | animasi-3d")
        return 2
    print(f"TIPE: {DESCRIBE[vtype]}")
    print(f"SKILL WAJIB ({len(REQUIRED[vtype])}):")
    missing = []
    for num in REQUIRED[vtype]:
        name, repo, desc, install = SKILLS[num]
        status = ""
        if check:
            ok = check_skill(num)
            if ok is True:
                status = " [TERINSTALL]"
            elif ok is False:
                status = " [BELUM — INSTALL DULU]"
                missing.append(num)
            else:
                status = " [CEK MANUAL — tidak bisa dicek otomatis]"
        print(f"  #{num:02d} {name} ({repo})")
        print(f"       {desc}{status}")
        print(f"       install: {install}")
    print(f"SKILL JANGAN DIPAKAI buat tipe ini: {', '.join('#%02d %s' % (n, SKILLS[n][0]) for n in FORBIDDEN[vtype])}")
    print("ATURAN BUKAN FOTO: animasi = karakter dibangun dari bentuk, tiap bagian")
    print("gerak sendiri. Foto di-zoom/pan/slide = BUKAN animasi, DILARANG.")
    if check:
        if missing:
            print(f"HASIL: FAIL — {len(missing)} skill wajib belum ter-install: {', '.join('#%02d' % n for n in missing)}")
            import_missing = [n for n in missing if n in IMPORT_MODULES]
            if import_missing:
                for n in import_missing:
                    trace = IMPORT_TRACE.get(n, {})
                    tried = ["python3 (system)"] + trace.get("venvs", [])
                    print(f"FIX #{n:02d} {SKILLS[n][0]}: import gagal di: "
                          f"{', '.join(tried)}")
                print("FIX: jalankan perintah ini persis, lalu ulangi "
                      "--check:")
                for cmdline in install_fix_lines(import_missing):
                    print(f"  {cmdline}")
                print("  python3 clipper-skill-selector.py --check "
                      f"{vtype}")
            return 1
        print("HASIL: PASS — semua skill wajib yang bisa dicek sudah ter-install.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
