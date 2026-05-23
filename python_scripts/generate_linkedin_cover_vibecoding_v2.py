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
            "A sleek 49-inch curved ultrawide monitor dominates the scene, glowing with the Cursor IDE in dark mode: "
            "vivid syntax-highlighted TypeScript code with purple ghost-text AI predictions streaming from Claude 3.7 Sonnet. "
            "A faint Cursor logo glow pulses in the bottom-right corner. Ambient LED strip lighting in deep violet and electric cyan "
            "washes the textured concrete walls. On the matte-black desk sits a custom mechanical keyboard with brass accent weights, "
            "an open Moleskine filled with handwritten system-architecture diagrams, a small terrarium succulent, and a ceramic cup of single-origin pour-over coffee. "
            "Warm amber sunset light streams through a large industrial sash window, creating long dramatic shadows across the walnut desk surface. "
            "Shallow depth of field, cinematic anamorphic color grading, photorealistic material textures, 8K UHD, extremely detailed, masterpiece"
        ),
    },
    {
        "filename": "linkedin-cover-vibecoding-02-ai-collaboration.jpg",
        "width": PERSONAL_W,
        "height": PERSONAL_H,
        "prompt": (
            "Photorealistic wide shot of a developer vibe-coding with Claude Code in a premium minimalist home office. "
            "A massive 49-inch curved ultrawide monitor shows a split view: on the left a terminal running Claude Code "
            "with natural-language commands auto-translating into Python, on the right a live preview of a Next.js app rendering in real time. "
            "Smart Nanoleaf ambient lighting in teal and violet reacts to screen content. The motorized standing desk is deliberately minimal: "
            "matte-white wireless mouse, Sony WH-1000XM5 headphones on a brass hook, and a small levitating plant pot. "
            "Through floor-to-ceiling windows, a softly blurred metropolitan skyline at blue hour glows with city lights. "
            "Cinematic widescreen composition, volumetric fog lighting, ultra-sharp focus on screen text, photorealistic, 8K, masterpiece"
        ),
    },
    {
        "filename": "linkedin-cover-vibecoding-03-mcp-agent-swarm.jpg",
        "width": PERSONAL_W,
        "height": PERSONAL_H,
        "prompt": (
            "Hyper-realistic wide photograph of an AI-native programming environment in a modern open-plan tech startup. "
            "Multiple floating semi-transparent tool nodes representing MCP servers (GitHub, Postgres, Slack, Browser) "
            "hover in mid-air, interconnected by glowing data-flow lines like a neural network graph. Soft blue and magenta rim lighting "
            "creates a creative, futuristic vibe. A developer silhouette works at a height-adjustable desk surrounded by these "
            "holographic agent-swarm projections. The office features exposed red-brick walls, mature Monstera plants, polished concrete floors, "
            "and a neon VIBE CODE sign on the far wall. Wide-angle lens, cinematic three-point lighting, photorealistic glass and metal materials, "
            "innovative tech culture aesthetic, 8K UHD, sharp focus, masterpiece"
        ),
    },
    {
        "filename": "linkedin-cover-vibecoding-04-macro-keyboard.jpg",
        "width": PERSONAL_W,
        "height": PERSONAL_H,
        "prompt": (
            "Extreme close-up macro photograph of a premium mechanical keyboard with translucent polycarbonate keycaps and vivid per-key RGB backlighting "
            "in a gradient from sunset orange to deep purple. In the beautifully blurred bokeh background, a large monitor displays Bolt.new "
            "or v0.dev generating a fullstack SaaS dashboard UI from a single natural-language prompt. A warm brass Banker's desk lamp "
            "creates a cozy late-night coding atmosphere. Beside the keyboard sits a hand-thrown ceramic mug with intricate rosetta latte art, "
            "a pair of premium leather-bound Field Notes notebooks, and AirPods Pro in a titanium case. Shallow depth of field, rich saturated colors, "
            "ultra-detailed textures on every keycap stem and switch housing, photorealistic photography style, 8K macro, sharp focus, masterpiece"
        ),
    },
    {
        "filename": "linkedin-cover-vibecoding-05-team-vibe-coding.jpg",
        "width": PERSONAL_W,
        "height": PERSONAL_H,
        "prompt": (
            "Professional corporate photography of a diverse tech team gathered around a massive interactive touchscreen "
            "displaying a Replit Agent workspace with auto-generated code and colorful real-time architecture diagrams. "
            "The team is engaged, smiling, and collaborative — one developer gestures toward the screen while another takes notes on a tablet. "
            "Bright modern office with floor-to-ceiling glass walls, abundant natural light from clerestory windows, and biophilic design with living moss walls. "
            "A small robot assistant sits on a side table. Clean, warm, inclusive environment. "
            "Corporate photography style, photorealistic skin tones and fabric textures, ultra-high detail, 8K UHD, sharp focus, masterpiece"
        ),
    },
    {
        "filename": "linkedin-cover-vibecoding-06-night-coding-session.jpg",
        "width": PERSONAL_W,
        "height": PERSONAL_H,
        "prompt": (
            "Cinematic wide photograph of a late-night vibe-coding session in a high-end developer loft. "
            "The only light comes from three monitors arranged in an arc: the center screen shows Cursor's Copilot++ "
            "generating a complex React component refactor, flanked by a Zed editor with AI chat and a Warp terminal. "
            "Purple and cyan bias lighting reflects off matte charcoal walls. On the desk: a mechanical keyboard with per-key underglow, "
            "a cut-crystal glass of Japanese whiskey on a slate coaster, an open Leuchtturm1917 with wireframe sketches and pen plots, "
            "and a vintage Leica M6 film camera. Outside the window, rain streaks blur neon city lights into painterly bokeh. "
            "Moody atmosphere, dramatic chiaroscuro lighting, photorealistic, 8K UHD, masterpiece"
        ),
    },
    {
        "filename": "linkedin-cover-vibecoding-07-nature-meets-code.jpg",
        "width": PERSONAL_W,
        "height": PERSONAL_H,
        "prompt": (
            "Ultra-realistic wide photograph merging nature and technology: a developer workspace set inside a lush glass conservatory "
            "overlooking a Japanese zen garden. Vibrant tropical plants and bonsai surround a clean white oak desk. "
            "A MacBook Pro displays Lovable.dev building a fullstack app from a voice prompt, with AI-generated preview rendering live. "
            "Sunlight filters through dense green Ficus foliage creating dappled light patterns on the keyboard and screen. "
            "A small bamboo shishi-odoshi fountain bubbles in the background. The scene feels serene, productive, and organic. "
            "High dynamic range, photorealistic botanical detail with visible leaf venation, warm natural color palette, 8K UHD, sharp focus, masterpiece"
        ),
    },
    {
        "filename": "linkedin-cover-vibecoding-08-ai-pair-programming.jpg",
        "width": PERSONAL_W,
        "height": PERSONAL_H,
        "prompt": (
            "Photorealistic wide shot of AI pair-programming concept. A focused developer sits comfortably in a Herman Miller ergonomic chair, "
            "facing a wall-sized ultra-thin OLED display. On the left third of the screen, Claude Code executes a terminal command; "
            "in the center, Cursor's Composer interface shows React code materializing in real time; "
            "on the right, a live browser preview hot-reloads instantly. The room is a Scandinavian-Japanese-inspired home office: "
            "light ash desk, off-white limewash walls, a single framed Dieter Rams design poster, and a cast-iron teapot on an induction warmer. "
            "Soft diffused daylight from a north-facing skylight above. Clean, aspirational, modern aesthetic. Photorealistic, 8K, sharp focus, masterpiece"
        ),
    },
    {
        "filename": "linkedin-cover-vibecoding-09-prompt-to-production.jpg",
        "width": PERSONAL_W,
        "height": PERSONAL_H,
        "prompt": (
            "Cinematic wide photograph showing the magic of modern vibe coding: a laptop screen displays the v0.dev interface "
            "where a single prompt is literally transforming into a beautiful deployed 3D SaaS dashboard that floats above the keyboard "
            "like holographic magic, with particle effects and glassmorphism UI components. The workspace is a designer-developer hybrid station: "
            "Wacom Cintiq drawing tablet, Apple Pencil, color-theory reference books, and a Pantone swatch fan fanned out. "
            "Warm tungsten desk lamp light contrasts with cool screen glow. Dark moody background, dramatic spotlight on the laptop. "
            "Magical realism photography style, photorealistic metal and glass textures, 8K UHD, ultra-detailed, masterpiece"
        ),
    },
    {
        "filename": "linkedin-cover-vibecoding-10-future-of-coding.jpg",
        "width": PERSONAL_W,
        "height": PERSONAL_H,
        "prompt": (
            "Hyper-realistic wide photograph envisioning the 2025+ future of coding. A developer wears sleek Apple Vision Pro-style "
            "lightweight AR glasses, gesturing in mid-air with tracked fingers to manipulate floating lines of TypeScript code "
            "and draggable glassmorphism UI component nodes in spatial computing space. Behind them, a floor-to-ceiling window "
            "reveals a futuristic eco-cityscape at twilight with autonomous electric drones, vertical gardens on skyscrapers, and neon signage. "
            "The office itself is ultra-modern: white Carrara marble desk, transparent LG OLED display, ambient floor lighting in electric blue and coral. "
            "The image balances futuristic spatial-tech with believable, grounded photorealism. Cinematic composition, volumetric god rays, "
            "photorealistic materials and fabric weaves, 8K UHD, sharp focus, masterpiece"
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
