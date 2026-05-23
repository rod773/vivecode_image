import requests
import os
import time
import random

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'public', 'linkedin-covers')
os.makedirs(OUTPUT_DIR, exist_ok=True)

BASE_URL = "https://image.pollinations.ai/prompt/"

# ── LinkedIn Cover Dimensions ──
# LinkedIn cover native dimensions:
#   Personal profile : 1584 x 396 px  (ratio 4:1)
#   Company page     : 1128 x 376 px  (ratio 3:1)
# We generate at 2× native size (well within the free tier) so the
# images remain crisp after cropping.
PERSONAL_W, PERSONAL_H = 2048, 512    # ~4:1
COMPANY_W,  COMPANY_H  = 1536, 512    # ~3:1
# Using a safe middle-ground resolution that balances quality and
# free-tier compatibility.  If you need true 4K, Pollinations.ai
# may require a paid key (enter.pollinations.ai).

# ── 10 Polished Prompts for "Vibe Coding" ──
covers = [
    {
        "filename": "linkedin-cover-vibecoding-01-golden-hour-desk.jpg",
        "width": PERSONAL_W,
        "height": PERSONAL_H,
        "prompt": (
            "Ultra-realistic wide panoramic photograph of a modern creative developer's desk at golden hour. "
            "A sleek curved ultrawide monitor dominates the scene, glowing with colorful syntax-highlighted code "
            "and a subtle pulsing AI-assistant cursor. Ambient LED strip lighting in deep purple and electric blue "
            "washes the walls. On the matte-black desk sits a custom mechanical keyboard with brass accents, "
            "an open leather notebook with handwritten flowcharts, a small potted succulent, and a cup of artisan coffee. "
            "Warm sunset light streams through a large industrial window, creating long dramatic shadows. "
            "Shallow depth of field, cinematic color grading, photorealistic textures, 8K UHD, extremely detailed, masterpiece"
        ),
    },
    {
        "filename": "linkedin-cover-vibecoding-02-ai-collaboration.jpg",
        "width": PERSONAL_W,
        "height": PERSONAL_H,
        "prompt": (
            "Photorealistic wide shot of a developer collaborating with an AI coding assistant in a premium home office. "
            "A massive 49-inch curved monitor shows a split view: on the left a natural-language chat with an AI, "
            "on the right Python code auto-generating line by line in real time. Smart ambient lighting in teal and violet "
            "creates a creative atmosphere. The standing desk is minimal: wireless mouse, noise-cancelling headphones, "
            "and a small holographic-style lamp. Through floor-to-ceiling windows, a blurred city skyline at dusk glows. "
            "Cinematic widescreen composition, volumetric lighting, ultra-sharp focus, photorealistic, 8K, masterpiece"
        ),
    },
    {
        "filename": "linkedin-cover-vibecoding-03-holographic-code.jpg",
        "width": PERSONAL_W,
        "height": PERSONAL_H,
        "prompt": (
            "Hyper-realistic wide photograph of an AI-assisted programming environment in a modern open-plan tech startup. "
            "Multiple floating semi-transparent code panels and documentation windows hover in mid-air "
            "(holographic projection effect). Soft blue and purple rim lighting creates a creative, futuristic vibe. "
            "A developer silhouette works at a standing desk surrounded by these glowing code projections. "
            "The office features exposed brick walls, lush green plants, and polished concrete floors. "
            "Wide-angle lens, cinematic lighting, photorealistic materials, innovative tech culture, 8K UHD, sharp focus, masterpiece"
        ),
    },
    {
        "filename": "linkedin-cover-vibecoding-04-macro-keyboard.jpg",
        "width": PERSONAL_W,
        "height": PERSONAL_H,
        "prompt": (
            "Extreme close-up macro photograph of a premium mechanical keyboard with translucent custom keycaps and vivid RGB backlighting. "
            "In the beautifully blurred bokeh background, a large monitor displays an AI coding-assistant interface generating JavaScript. "
            "A warm brass desk lamp creates a cozy late-night coding atmosphere. Beside the keyboard sits a ceramic mug with intricate latte art, "
            "a pair of premium leather-bound developer notebooks, and wireless earbuds. Shallow depth of field, rich saturated colors, "
            "ultra-detailed textures on every keycap, photorealistic photography style, 8K macro, sharp focus, masterpiece"
        ),
    },
    {
        "filename": "linkedin-cover-vibecoding-05-team-collaboration.jpg",
        "width": PERSONAL_W,
        "height": PERSONAL_H,
        "prompt": (
            "Professional corporate photography of a diverse tech team gathered around a massive interactive touchscreen "
            "displaying AI-generated code and colorful architecture diagrams. The team is engaged, smiling, and collaborative. "
            "Bright modern office with glass walls, abundant natural light from large windows, and biophilic design with hanging plants. "
            "One developer points at the screen while explaining a concept. Clean, warm, inclusive environment. "
            "Corporate photography style, photorealistic skin tones, ultra-high detail, 8K UHD, sharp focus, masterpiece"
        ),
    },
    {
        "filename": "linkedin-cover-vibecoding-06-night-coding-session.jpg",
        "width": PERSONAL_W,
        "height": PERSONAL_H,
        "prompt": (
            "Cinematic wide photograph of a late-night coding session in a high-end developer loft. "
            "The only light comes from three monitors arranged in an arc: the center screen shows a dark-themed IDE with AI suggestions, "
            "flanked by reference docs and a terminal. Purple and cyan bias lighting reflects off matte walls. "
            "On the desk: a mechanical keyboard with underglow, a glass of whiskey on a slate coaster, "
            "an open Moleskine with wireframe sketches, and a vintage film camera. Outside the window, rain streaks blur city lights. "
            "Moody atmosphere, dramatic chiaroscuro lighting, photorealistic, 8K UHD, masterpiece"
        ),
    },
    {
        "filename": "linkedin-cover-vibecoding-07-nature-meets-code.jpg",
        "width": PERSONAL_W,
        "height": PERSONAL_H,
        "prompt": (
            "Ultra-realistic wide photograph merging nature and technology: a developer workspace set inside a lush glass conservatory. "
            "Vibrant tropical plants surround a clean white desk. A MacBook Pro displays a generative-AI art tool alongside code. "
            "Sunlight filters through dense green foliage creating dappled light patterns on the keyboard and screen. "
            "A small fountain bubbles in the background. The scene feels serene, productive, and organic. "
            "High dynamic range, photorealistic botanical detail, warm natural color palette, 8K UHD, sharp focus, masterpiece"
        ),
    },
    {
        "filename": "linkedin-cover-vibecoding-08-ai-pair-programming.jpg",
        "width": PERSONAL_W,
        "height": PERSONAL_H,
        "prompt": (
            "Photorealistic wide shot of AI pair-programming concept. A young developer sits comfortably in an ergonomic chair, "
            "facing a wall-sized ultra-thin display. On the left half of the screen, a friendly AI avatar (subtle, not cartoonish) "
            "responds in a chat pane; on the right half, elegant React code materializes in real time. "
            "The room is a Scandinavian-inspired home office: light oak desk, white walls, a single framed retro tech poster. "
            "Soft daylight from a skylight above. Clean, aspirational, modern aesthetic. Photorealistic, 8K, sharp focus, masterpiece"
        ),
    },
    {
        "filename": "linkedin-cover-vibecoding-09-code-to-reality.jpg",
        "width": PERSONAL_W,
        "height": PERSONAL_H,
        "prompt": (
            "Cinematic wide photograph showing the magic of vibe coding: code on a laptop screen literally transforming into "
            "a beautiful 3D rendered object (a sleek app interface) that floats above the keyboard like holographic magic. "
            "The workspace is a designer-developer hybrid station: drawing tablet, stylus, color-reference books, and a pantone swatch fan. "
            "Warm tungsten desk lamp light contrasts with cool screen glow. Dark moody background, dramatic spotlight on the laptop. "
            "Magical realism photography style, photorealistic textures, 8K UHD, ultra-detailed, masterpiece"
        ),
    },
    {
        "filename": "linkedin-cover-vibecoding-10-future-of-coding.jpg",
        "width": PERSONAL_W,
        "height": PERSONAL_H,
        "prompt": (
            "Hyper-realistic wide photograph envisioning the future of coding. A developer wearing sleek AR glasses "
            "gestures in mid-air, manipulating floating lines of code and UI component nodes with hand-tracking. "
            "Behind them, a floor-to-ceiling window reveals a futuristic cityscape at twilight with autonomous drones and neon signage. "
            "The office itself is ultra-modern: white marble desk, transparent OLED display, ambient floor lighting in electric blue. "
            "The image balances futuristic tech with believable, grounded photorealism. Cinematic composition, volumetric light rays, "
            "photorealistic materials, 8K UHD, sharp focus, masterpiece"
        ),
    },
]


def generate_image(filename: str, prompt: str, seed: int, width: int, height: int) -> bool:
    """Download a single image from Pollinations.ai flux-realism."""
    filepath = os.path.join(OUTPUT_DIR, filename)

    # Skip if already present and reasonably large (>100 KB)
    if os.path.exists(filepath) and os.path.getsize(filepath) > 100_000:
        print(f"  [SKIP] Already exists: {filename}")
        return True

    url = (
        f"{BASE_URL}{requests.utils.quote(prompt)}"
        f"?width={width}&height={height}&seed={seed}&nologo=true"
        f"&nocache={int(time.time())}"
    )

    try:
        print(f"  [GEN] {filename} ({width}x{height})")
        response = requests.get(url, timeout=300)

        if response.status_code == 200 and len(response.content) > 50_000:
            with open(filepath, "wb") as f:
                f.write(response.content)
            print(f"  [OK]  {filename} ({len(response.content):,} bytes)")
            return True
        else:
            print(
                f"  [ERR] HTTP {response.status_code} or small payload "
                f"({len(response.content):,} bytes)"
            )
            if os.path.exists(filepath):
                os.remove(filepath)
            return False
    except Exception as exc:
        print(f"  [ERR] {exc}")
        return False


def main() -> None:
    print("=" * 70)
    print("  LinkedIn Cover Image Generator v2")
    print("  Theme : Vibe Coding")
    print("  Model : default / flux (Pollinations.ai free tier)")
    print("=" * 70)

    success = failed = 0

    for i, cover in enumerate(covers, 1):
        print(f"\n[{i:02d}/{len(covers):02d}] {cover['filename']}")
        seed = random.randint(1_000, 99_999)

        ok = generate_image(
            cover["filename"],
            cover["prompt"],
            seed,
            cover["width"],
            cover["height"],
        )

        if ok:
            success += 1
        else:
            failed += 1
            print(f"  [RETRY] {cover['filename']} ...")
            time.sleep(5)
            ok2 = generate_image(
                cover["filename"],
                cover["prompt"],
                seed + 1,
                cover["width"],
                cover["height"],
            )
            if ok2:
                failed -= 1
                success += 1

        # Polite rate-limiting delay between images (free tier friendly)
        if i < len(covers):
            time.sleep(8)

    print("\n" + "=" * 70)
    print(f"  Done!  Success: {success}  |  Failed: {failed}")
    print(f"  Output folder: {os.path.abspath(OUTPUT_DIR)}")
    print("=" * 70)
    print("\n  Recommended LinkedIn crop sizes:")
    print("    • Personal profile : 1584 x 396 px")
    print("    • Company page     : 1128 x 376 px")
    print("  The generated images are 2.5×–4× larger so they stay sharp")
    print("  after cropping. Use any photo editor to crop to the exact")
    print("  LinkedIn dimensions.")
    print("=" * 70)


if __name__ == "__main__":
    main()
