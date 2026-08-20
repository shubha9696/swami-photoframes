from PIL import Image
import os

# Ensure output directory exists
os.makedirs("swami-photoframes/images/products", exist_ok=True)

# Load images
img1 = Image.open("swami-photoframes/images/frame1.jpg")
img3 = Image.open("swami-photoframes/images/frame3.jpg")
img4 = Image.open("swami-photoframes/images/frame4.jpg")

# Crops (name, source_img, box=(left, upper, right, lower))
crops = [
    # Devotional / Spiritual
    ("radha_krishna_large", img1, (60, 90, 570, 480)),
    ("hanuman_gold", img1, (260, 490, 520, 755)),
    
    # Spiritual / Deities
    ("swami_samarth", img3, (260, 230, 445, 440)),
    ("shivaji_maharaj", img3, (120, 400, 300, 575)),
    
    # Modern / Animals / Landscapes
    ("panda_art", img3, (450, 230, 540, 340)),
    ("lion_majestic", img3, (440, 385, 535, 480)),
    ("cottage_landscape", img3, (445, 480, 576, 610)),
    
    # Pop culture / Nature / Custom
    ("luffy_anime", img4, (155, 288, 275, 490)),
    ("elephant_decor", img4, (140, 45, 365, 190)),
    ("hanuman_standing", img4, (0, 400, 155, 690)),
    ("ocean_wave_round", img4, (240, 440, 415, 715)),
    ("virgin_mary", img4, (415, 525, 510, 820)),
]

for name, img, box in crops:
    try:
        cropped = img.crop(box)
        # Resize to a standard height/width ratio or just save it
        cropped.save(f"swami-photoframes/images/products/{name}.jpg", "JPEG", quality=95)
        print(f"Saved products/{name}.jpg {cropped.size}")
    except Exception as e:
        print(f"Error cropping {name}: {e}")
