from PIL import Image, ImageDraw
import os, subprocess

os.makedirs("frames", exist_ok=True)

for i in range(60):  # 2 detik @ 30 fps
    img = Image.new("RGB", (640, 360), "black")
    d = ImageDraw.Draw(img)
    x = 40 + i * 10
    d.ellipse([x-20, 160, x+20, 200], fill="cyan")
    img.save(f"frames/frame_{i:03d}.png")

subprocess.run([
    "ffmpeg", "-framerate", "30",
    "-i", "frames/frame_%03d.png",
    "-c:v", "libx264", "-pix_fmt", "yuv420p",
    "-y", "output.mp4"
])