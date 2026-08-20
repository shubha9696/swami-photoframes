import urllib.request
import os

os.makedirs("swami-photoframes/images/products", exist_ok=True)

# List of URLs to download high-quality images from stable sources
images_to_download = {
    "radha_krishna_large.jpg": [
        "https://upload.wikimedia.org/wikipedia/commons/7/70/Raja_Ravi_Varma_-_Radha_Krishna.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/b/b2/Radha_and_Krishna_oil_on_canvas_by_Raja_Ravi_Varma.jpg"
    ],
    "hanuman_gold.jpg": [
        "https://upload.wikimedia.org/wikipedia/commons/b/b0/Hanuman_by_Raja_Ravi_Varma.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/e/ec/Hanumana.jpg"
    ],
    "swami_samarth.jpg": [
        "https://upload.wikimedia.org/wikipedia/commons/c/c5/Swami_Samarth.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/5/52/Swami_Samarth_Maharaj.jpg"
    ],
    "shivaji_maharaj.jpg": [
        "https://upload.wikimedia.org/wikipedia/commons/8/85/Shivaji_portrait.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/7/7c/Chhatrapati_Shivaji_Maharaj.png"
    ],
    "panda_art.jpg": [
        "https://images.unsplash.com/photo-1564349683136-77e08dba1ef7?auto=format&fit=crop&w=600&h=800&q=80",
        "https://images.unsplash.com/photo-1598974357801-cbca100e65d3?auto=format&fit=crop&w=600&h=800&q=80"
    ],
    "lion_majestic.jpg": [
        "https://images.unsplash.com/photo-1546182990-dffeafbe841d?auto=format&fit=crop&w=600&h=800&q=80",
        "https://images.unsplash.com/photo-1614027164847-1b2809eb7b9b?auto=format&fit=crop&w=600&h=800&q=80"
    ],
    "cottage_landscape.jpg": [
        "https://images.unsplash.com/photo-1470071459604-3b5ec3a7fe05?auto=format&fit=crop&w=600&h=800&q=80",
        "https://images.unsplash.com/photo-1506744038136-46273834b3fb?auto=format&fit=crop&w=600&h=800&q=80"
    ],
    "luffy_anime.jpg": [
        "https://images.unsplash.com/photo-1607604276583-eef5d076aa5f?auto=format&fit=crop&w=600&h=800&q=80",
        "https://images.unsplash.com/photo-1578632767115-351597cf2477?auto=format&fit=crop&w=600&h=800&q=80"
    ],
    "elephant_decor.jpg": [
        "https://images.unsplash.com/photo-1581852013107-62afe9488a88?auto=format&fit=crop&w=800&h=600&q=80",
        "https://images.unsplash.com/photo-1557050543-4d5f4e07ef46?auto=format&fit=crop&w=800&h=600&q=80"
    ],
    "hanuman_standing.jpg": [
        "https://upload.wikimedia.org/wikipedia/commons/0/07/Hanuman_bearing_the_mountains.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/f/fe/Hanum%C4%81n_with_R%C4%81ma_and_Lak%E1%B9%A3ma%E1%B9%87a.jpg"
    ],
    "ocean_wave_round.jpg": [
        "https://images.unsplash.com/photo-1505118380757-91f5f5632de0?auto=format&fit=crop&w=600&h=600&q=80",
        "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=600&h=600&q=80"
    ],
    "virgin_mary.jpg": [
        "https://upload.wikimedia.org/wikipedia/commons/b/b1/Sassoferrato_-_The_Virgin_in_Prayer_-_Google_Art_Project.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/f/f3/Virgin_Mary_by_Sassoferrato.jpg"
    ],
}

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}

for filename, urls in images_to_download.items():
    success = False
    for url in urls:
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=15) as response:
                with open(f"swami-photoframes/images/products/{filename}", "wb") as f:
                    f.write(response.read())
            print(f"Successfully downloaded {filename} from {url}")
            success = True
            break
        except Exception as e:
            print(f"Failed {filename} from {url}: {e}")
    if not success:
        print(f"CRITICAL: Could not download {filename}")
