from PIL import Image
from pathlib import Path
for p in sorted(Path("photos").glob("photo-*.jpeg")):
    with Image.open(p) as im:
        print(p.name, im.size)
