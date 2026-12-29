from PIL import Image, ImageDraw
import os, subprocess, sys

os.makedirs("frames", exist_ok=True)

for i in range(60):
    img = Image.new("RGB", (640, 360), "black")
    d = ImageDraw.Draw(img)
    x = 40 + i * 10
    d.ellipse([x-20, 160, x+20, 200], fill="cyan")
    img.save(f"frames/frame_{i:03d}.png")

result = subprocess.run([
    "ffmpeg", "-y", "-framerate", "30",
    "-i", "frames/frame_%03d.png",
    "-c:v", "libx264", "-pix_fmt", "yuv420p",
    "output.mp4"
])

if result.returncode != 0:
    print("ffmpeg gagal", file=sys.stderr)
    sys.exit(1)

if not os.path.exists("output.mp4"):
    print("output.mp4 tidak terbentuk", file=sys.stderr)
    sys.exit(1)
