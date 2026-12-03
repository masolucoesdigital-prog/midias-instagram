"""Utilitarios comuns para os Reels (reaproveita o modelo_reels.py).
Renderiza cenas, junta com concat e adiciona faixa de audio silenciosa (AAC)."""
import os, subprocess, sys, tempfile
_argv = sys.argv
sys.argv = [_argv[0]]
_cwd = os.getcwd()
os.chdir(tempfile.gettempdir())  # o modelo cria a pasta "out" no import
from modelo_reels import *  # noqa
import modelo_reels as M
os.chdir(_cwd)
sys.argv = _argv

SAFE_BOTTOM = H - 350  # area coberta pela interface do Instagram


def render_frame(scenes, i, t, fade=0.25):
    name, fn, dur = scenes[i]
    fr = fn(t, dur)
    chrome(fr, i, len(scenes), t, dur)
    img = fr.img
    a = 1.0
    if i > 0 and t < fade:
        a = t / fade
    if i < len(scenes) - 1 and t > dur - fade:
        a = min(a, (dur - t) / fade)
    if a < 1:
        img = Image.blend(M.BG, img, clamp(a))
    return img.convert("RGB")


def preview(scenes, specs, out):
    os.makedirs(out, exist_ok=True)
    for spec in specs:
        i, t = spec.split("@")
        p = f"{out}/prev_{i}_{t}.png"
        render_frame(scenes, int(i), float(t)).save(p)
        print(p)


def render(scenes, final, work):
    os.makedirs(work, exist_ok=True)
    parts = []
    for i, (name, fn, dur) in enumerate(scenes):
        part = f"{work}/{name}.mp4"
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
               "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
               "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", part]
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for k in range(int(round(dur * FPS))):
            proc.stdin.write(render_frame(scenes, i, k / FPS).tobytes())
        proc.stdin.close()
        assert proc.wait() == 0
        parts.append(part)
    lst = f"{work}/lista.txt"
    with open(lst, "w") as f:
        for p in parts:
            f.write(f"file '{os.path.abspath(p)}'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k",
                    "-shortest", "-movflags", "+faststart", final], check=True)
    print("ok", final)


def main(scenes, final):
    if sys.argv[1] == "preview":
        preview(scenes, sys.argv[3:], sys.argv[2])
    else:
        render(scenes, final, sys.argv[2])
