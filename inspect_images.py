from PIL import Image

for name in ['frame1', 'frame2', 'frame3', 'frame4']:
    path = f"swami-photoframes/images/{name}.jpg"
    try:
        img = Image.open(path)
        print(f"{name}: {img.size}")
    except Exception as e:
        print(f"Error {name}: {e}")
