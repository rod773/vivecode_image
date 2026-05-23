import urllib.request
import os
import time
from PIL import Image
import io

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'public')
os.makedirs(OUTPUT_DIR, exist_ok=True)

COVERS_DIR = os.path.join(os.path.dirname(__file__), '..', 'public', 'linkedin-covers')
os.makedirs(COVERS_DIR, exist_ok=True)

covers = [
    {
        'filename': 'linkedin-cover-vibecoding-01.jpg',
        'prompt': 'Wide panoramic modern creative developer workspace at golden hour, large ultra-wide monitor displaying colorful AI-generated code, ambient purple and blue LED lighting, minimalist desk with mechanical keyboard, notebook, plant, sunset light through window, cinematic photography, photorealistic, professional tech atmosphere',
    },
    {
        'filename': 'linkedin-cover-vibecoding-02.jpg',
        'prompt': 'Developer collaborating with AI coding assistant on large monitor, split screen with conversation and auto-generated code, modern tech workspace with blue-purple ambient glow, sleek desk, city dusk view through window, cinematic widescreen, photorealistic, innovative atmosphere',
    },
    {
        'filename': 'linkedin-cover-vibecoding-03.jpg',
        'prompt': 'Modern open-plan tech office with floating code panels and holographic projections, developer at standing desk, creative blue and purple lighting, startup office aesthetic with plants and modern furniture, wide angle cinematic lens, photorealistic, innovative tech culture',
    },
    {
        'filename': 'linkedin-cover-vibecoding-04.jpg',
        'prompt': 'Modern mechanical keyboard with colorful keycaps and LED backlighting on clean desk, computer monitor in background displaying programming code, warm desk lamp, coffee mug and headphones, cozy coding atmosphere, shallow depth of field, photorealistic photography',
    },
    {
        'filename': 'linkedin-cover-vibecoding-05.jpg',
        'prompt': 'Modern tech startup office with diverse team gathered around large screen displaying AI code and architecture diagrams, bright office with glass walls and plants, natural daylight, collaborative energy, corporate photography style, photorealistic, inclusive atmosphere',
    },
]

LINKEDIN_COVER_W, LINKEDIN_COVER_H = 1584, 396

def generate_image(filename, prompt, seed):
    filepath = os.path.join(COVERS_DIR, filename)
    if os.path.exists(filepath) and os.path.getsize(filepath) > 50000:
        print(f"  [SKIP] {filename} exists")
        return True

    url = (f"https://image.pollinations.ai/prompt/{urllib.request.quote(prompt)}"
           f"?nologo=true&model=flux-realism&seed={seed}")

    for attempt in range(3):
        try:
            print(f"  [GEN] {filename} (attempt {attempt+1})...")
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            resp = urllib.request.urlopen(req, timeout=120)
            data = resp.read()

            if len(data) < 10000:
                print(f"  [ERR] Too small ({len(data)}B)")
                time.sleep(20)
                continue

            # Process to LinkedIn cover dimensions
            img = Image.open(io.BytesIO(data))
            img_w, img_h = img.size

            # Crop to LinkedIn cover aspect ratio (1584:396 = 4:1)
            target_ratio = LINKEDIN_COVER_W / LINKEDIN_COVER_H
            current_ratio = img_w / img_h

            if current_ratio > target_ratio:
                new_w = int(img_h * target_ratio)
                offset = (img_w - new_w) // 2
                img = img.crop((offset, 0, offset + new_w, img_h))
            else:
                new_h = int(img_w / target_ratio)
                offset = (img_h - new_h) // 2
                img = img.crop((0, offset, img_w, offset + new_h))

            img = img.resize((LINKEDIN_COVER_W, LINKEDIN_COVER_H), Image.LANCZOS)
            img.save(filepath, 'JPEG', quality=95)
            print(f"  [OK] {filename} ({len(data)}B -> {os.path.getsize(filepath)}B, {LINKEDIN_COVER_W}x{LINKEDIN_COVER_H})")
            return True

        except Exception as e:
            print(f"  [ERR] Attempt {attempt+1}: {e}")
            time.sleep(30)

    return False

print("=" * 60)
print("Generating LinkedIn Cover Images - Vibe Coding Theme")
print("Output: linkedin-covers/ directory")
print("=" * 60)

success = 0
failed = 0
base_seed = int(time.time()) % 100000

for i, cover in enumerate(covers, 1):
    print(f"\n[{i}/{len(covers)}] {cover['filename']}")
    print(f"  Prompt: {cover['prompt'][:80]}...")

    if generate_image(cover['filename'], cover['prompt'], base_seed + i * 10):
        success += 1
    else:
        failed += 1

    if i < len(covers):
        delay = 30
        print(f"  Waiting {delay}s before next request...")
        time.sleep(delay)

print("\n" + "=" * 60)
print(f"Done! {success} successful, {failed} failed")
print(f"Images in: {COVERS_DIR}")
print(f"Size: {LINKEDIN_COVER_W}x{LINKEDIN_COVER_H}px (LinkedIn personal profile cover)")
print("=" * 60)
