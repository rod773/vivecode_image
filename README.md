# Vibe Coding - LinkedIn Cover Images 🚀

High-resolution realistic images of **vibe coding** (AI-assisted programming) for LinkedIn portal covers, generated with AI.

![Vibe Coding](public/linkedin-covers/linkedin-cover-vibecoding-02-ai-collaboration.jpg)

## What is Vibe Coding?

*"Vibe coding"* is a term coined by Andrej Karpathy describing the new paradigm where developers describe what they want in natural language and AI generates the code in real time. It's the intersection of human creativity and AI productivity.

## 📸 Preview

| Image | Description |
|-------|------------|
| 01 | Golden Hour Desk - Developer workspace at sunset |
| 02 | AI Collaboration - Split-screen AI pair programming |
| 03 | Holographic Code - Floating code panels |
| 04 | Macro Keyboard - Mechanical keyboard close-up |
| 05 | Team Collaboration - Diverse tech team |
| 06 | Night Coding Session - Late night deep work |
| 07 | Nature Meets Code - Biophilic workspace |
| 08 | AI Pair Programming - Futuristic coding setup |
| 09 | Code to Reality - Holographic UI design |
| 10 | Future of Coding - AR glasses developer |

> [!NOTE]
> Images 02-10 are generated. Image 01 requires re-generation when Pollinations API rate limit resets.

## 🎯 LinkedIn Cover Dimensions

| Type | Size | Ratio |
|------|------|-------|
| Personal Profile | 1584 x 396 px | 4:1 |
| Company Page | 1128 x 376 px | 3:1 |

The generated images are 2048x512px (personal) and 1536x512px (company), larger than native size so they remain crisp after cropping.

## 🛠️ How It Works

The images are generated using [Pollinations.ai](https://image.pollinations.ai) free tier API:

```
https://image.pollinations.ai/prompt/{prompt}?width={w}&height={h}&seed={s}&nologo=true
```

### Key Parameters
- **Model:** `flux-realism` - high quality photorealistic output
- **Resolution:** 2048x512 / 1536x512 pixels
- **nologo:** Removes the Pollinations watermark

### Rate Limits
Free tier allows **1 concurrent request per IP**. The scripts handle this with delays between requests. If you get HTTP 402, wait ~30 seconds and retry.

## 📁 Project Structure

```
vivecode_image/
├── PROMPTS.md              # All prompts used for generation
├── python_scripts/
│   ├── generate_linkedin_cover_vibecoding_v2.py   # LinkedIn cover generator (latest)
│   ├── generate_linkedin_cover_vibecoding.py       # LinkedIn cover generator (v1)
│   ├── generate_realistic_card_images.py           # Card image generator (Pollinations)
│   ├── generate_all_card_images.py                 # Batch card generator
│   ├── generate_remaining_images.py                # High quality card generator
│   ├── generate_card_images.py                     # PIL-based card generator
│   └── generate_card_images_final.py               # PIL-based card generator (HD)
├── public/
│   ├── linkedin-cover-vibecoding-05.jpg            # Previous generation
│   └── linkedin-covers/                            # LinkedIn cover outputs
│       ├── linkedin-cover-vibecoding-02-ai-collaboration.jpg
│       ├── linkedin-cover-vibecoding-03-holographic-code.jpg
│       ├── ...
│       └── linkedin-cover-vibecoding-10-future-of-coding.jpg
├── .gitignore
└── README.md
```

## 🚀 Usage

### Generate All Images
```bash
cd python_scripts
python generate_linkedin_cover_vibecoding_v2.py
```

### Generate Individual Cards
```bash
python generate_realistic_card_images.py   # Service cards with Pollinations
python generate_all_card_images.py          # Batch all cards
python generate_remaining_images.py         # High quality remaining cards
```

### Generate via PIL (No API needed)
```bash
python generate_card_images.py              # 400x300px gradient cards
python generate_card_images_final.py        # 1024x768px gradient cards
```

> [!TIP]
> The PIL-based scripts work offline and don't require any API keys.

## 📝 Prompts

All 10 prompts are documented in [`PROMPTS.md`](PROMPTS.md). Each prompt is carefully crafted with:
- Scene description (workspace, lighting, atmosphere)
- Photorealism keywords (cinematic, 8K UHD, photorealistic)
- Composition details (wide angle, shallow depth of field)
- Mood setting (creative, productive, futuristic)

### Example Prompt
```
Ultra-realistic wide panoramic photograph of a modern creative developer's desk at golden hour.
A sleek curved ultrawide monitor dominates the scene, glowing with colorful syntax-highlighted code
and a subtle pulsing AI-assistant cursor. Ambient LED strip lighting in deep purple and electric blue.
Cinematic color grading, photorealistic textures, 8K UHD, extremely detailed, masterpiece.
```

## 🔧 Requirements

- Python 3.8+
- `requests` library (`pip install requests`)
- `Pillow` library (`pip install Pillow`)
- Internet connection (for Pollinations.ai API)

## ⚠️ Notes

- The Pollinations.ai free tier has rate limits. If you get 402 errors, wait 30-60 seconds between requests.
- For unlimited access, get an API key at [enter.pollinations.ai](https://enter.pollinations.ai)
- Images are generated with the `flux-realism` model for maximum photorealism.
- All images are free to use for personal and commercial LinkedIn profiles.

## 📄 License

MIT - Free to use, modify, and share.

---

Made with ❤️ and AI
