# Vibe Coding - LinkedIn Cover Prompts

Prompts for generating high-resolution realistic images of "vibe coding" (AI-assisted programming)
for LinkedIn portal covers using Pollinations.ai image generation API.

## How to Use

Run any script in `python_scripts/`:
```bash
python python_scripts/generate_all_card_images.py
python python_scripts/generate_linkedin_cover_vibecoding_v2.py
```

## LinkedIn Cover Prompts (Vibe Coding Theme)

### 01 - Golden Hour Desk
```
Ultra-realistic wide panoramic photograph of a modern creative developer's desk at golden hour.
A sleek curved ultrawide monitor dominates the scene, glowing with colorful syntax-highlighted code
and a subtle pulsing AI-assistant cursor. Ambient LED strip lighting in deep purple and electric blue
washes the walls. On the matte-black desk sits a custom mechanical keyboard with brass accents,
an open leather notebook with handwritten flowcharts, a small potted succulent, and a cup of artisan coffee.
Warm sunset light streams through a large industrial window, creating long dramatic shadows.
Shallow depth of field, cinematic color grading, photorealistic textures, 8K UHD, extremely detailed, masterpiece
```

### 02 - AI Collaboration
```
Photorealistic wide shot of a developer collaborating with an AI coding assistant in a premium home office.
A massive 49-inch curved monitor shows a split view: on the left a natural-language chat with an AI,
on the right Python code auto-generating line by line in real time. Smart ambient lighting in teal and violet
creates a creative atmosphere. The standing desk is minimal: wireless mouse, noise-cancelling headphones,
and a small holographic-style lamp. Through floor-to-ceiling windows, a blurred city skyline at dusk glows.
Cinematic widescreen composition, volumetric lighting, ultra-sharp focus, photorealistic, 8K, masterpiece
```

### 03 - Holographic Code
```
Hyper-realistic wide photograph of an AI-assisted programming environment in a modern open-plan tech startup.
Multiple floating semi-transparent code panels and documentation windows hover in mid-air
(holographic projection effect). Soft blue and purple rim lighting creates a creative, futuristic vibe.
A developer silhouette works at a standing desk surrounded by these glowing code projections.
The office features exposed brick walls, lush green plants, and polished concrete floors.
Wide-angle lens, cinematic lighting, photorealistic materials, innovative tech culture, 8K UHD, sharp focus, masterpiece
```

### 04 - Macro Keyboard
```
Extreme close-up macro photograph of a premium mechanical keyboard with translucent custom keycaps and vivid RGB backlighting.
In the beautifully blurred bokeh background, a large monitor displays an AI coding-assistant interface generating JavaScript.
A warm brass desk lamp creates a cozy late-night coding atmosphere. Beside the keyboard sits a ceramic mug with intricate latte art,
a pair of premium leather-bound developer notebooks, and wireless earbuds. Shallow depth of field, rich saturated colors,
ultra-detailed textures on every keycap, photorealistic photography style, 8K macro, sharp focus, masterpiece
```

### 05 - Team Collaboration
```
Professional corporate photography of a diverse tech team gathered around a massive interactive touchscreen
displaying AI-generated code and colorful architecture diagrams. The team is engaged, smiling, and collaborative.
Bright modern office with glass walls, abundant natural light from large windows, and biophilic design with hanging plants.
One developer points at the screen while explaining a concept. Clean, warm, inclusive environment.
Corporate photography style, photorealistic skin tones, ultra-high detail, 8K UHD, sharp focus, masterpiece
```

### 06 - Night Coding Session
```
Cinematic wide photograph of a late-night coding session in a high-end developer loft.
The only light comes from three monitors arranged in an arc: the center screen shows a dark-themed IDE with AI suggestions,
flanked by reference docs and a terminal. Purple and cyan bias lighting reflects off matte walls.
On the desk: a mechanical keyboard with underglow, a glass of whiskey on a slate coaster,
an open Moleskine with wireframe sketches, and a vintage film camera. Outside the window, rain streaks blur city lights.
Moody atmosphere, dramatic chiaroscuro lighting, photorealistic, 8K UHD, masterpiece
```

### 07 - Nature Meets Code
```
Ultra-realistic wide photograph merging nature and technology: a developer workspace set inside a lush glass conservatory.
Vibrant tropical plants surround a clean white desk. A MacBook Pro displays a generative-AI art tool alongside code.
Sunlight filters through dense green foliage creating dappled light patterns on the keyboard and screen.
A small fountain bubbles in the background. The scene feels serene, productive, and organic.
High dynamic range, photorealistic botanical detail, warm natural color palette, 8K UHD, sharp focus, masterpiece
```

### 08 - AI Pair Programming
```
Photorealistic wide shot of AI pair-programming concept. A young developer sits comfortably in an ergonomic chair,
facing a wall-sized ultra-thin display. On the left half of the screen, a friendly AI avatar (subtle, not cartoonish)
responds in a chat pane; on the right half, elegant React code materializes in real time.
The room is a Scandinavian-inspired home office: light oak desk, white walls, a single framed retro tech poster.
Soft daylight from a skylight above. Clean, aspirational, modern aesthetic. Photorealistic, 8K, sharp focus, masterpiece
```

### 09 - Code to Reality
```
Cinematic wide photograph showing the magic of vibe coding: code on a laptop screen literally transforming into
a beautiful 3D rendered object (a sleek app interface) that floats above the keyboard like holographic magic.
The workspace is a designer-developer hybrid station: drawing tablet, stylus, color-reference books, and a pantone swatch fan.
Warm tungsten desk lamp light contrasts with cool screen glow. Dark moody background, dramatic spotlight on the laptop.
Magical realism photography style, photorealistic textures, 8K UHD, ultra-detailed, masterpiece
```

### 10 - Future of Coding
```
Hyper-realistic wide photograph envisioning the future of coding. A developer wearing sleek AR glasses
gestures in mid-air, manipulating floating lines of code and UI component nodes with hand-tracking.
Behind them, a floor-to-ceiling window reveals a futuristic cityscape at twilight with autonomous drones and neon signage.
The office itself is ultra-modern: white marble desk, transparent OLED display, ambient floor lighting in electric blue.
The image balances futuristic tech with believable, grounded photorealism. Cinematic composition, volumetric light rays,
photorealistic materials, 8K UHD, sharp focus, masterpiece
```

## API Parameters

- **Endpoint:** `https://image.pollinations.ai/prompt/{prompt}`
- **Model:** `flux-realism` (high quality realistic images)
- **Size:** `2048x512` (personal profile) / `1536x512` (company page)
- **Flags:** `nologo=true` to remove watermark
- **Rate limit:** Free tier allows 1 concurrent request per IP

## License

Free to use. Generated with Pollinations.ai free tier.
