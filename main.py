
import os
from PIL import Image, ImageDraw, ImageFont
from moviepy import ImageClip

OUTPUT = "videos"
os.makedirs(OUTPUT, exist_ok=True)

FACTS = [
    ("SPACE IS SILENT", "Sound cannot travel through space."),
    ("OCTOPUS HAS 3 HEARTS", "Two hearts pump blood to the gills."),
    ("VENUS IS HOT", "Venus is hotter than Mercury."),
    ("SHARKS ARE ANCIENT", "Sharks existed before trees."),
    ("HONEY LASTS LONG", "Honey can stay edible for years.")
]

def create_video(index, title, fact):
    image = Image.new("RGB", (1080, 1920), (12, 18, 35))
    draw = ImageDraw.Draw(image)

    try:
        big = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 76
        )
        small = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 43
        )
    except:
        big = ImageFont.load_default()
        small = big

    draw.text((75, 650), title, fill="white", font=big)
    draw.text((75, 950), fact, fill=(100, 220, 255), font=small)

    path = f"{OUTPUT}/frame_{index}.png"
    image.save(path)

    clip = ImageClip(path).with_duration(12)
    clip.write_videofile(
        f"{OUTPUT}/short_{index}.mp4",
        fps=24,
        codec="libx264",
        audio=False,
        logger=None
    )

for i, (title, fact) in enumerate(FACTS, start=1):
    create_video(i, title, fact)

print("5 videos created!")
