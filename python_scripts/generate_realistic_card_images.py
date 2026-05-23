import requests
import os
import time

# Configuration
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'public')
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Using Pollinations.ai - free AI image generation, no API key required
BASE_URL = "https://image.pollinations.ai/prompt/"

# Card definitions with detailed prompts for realistic images
cards = [
    # Service Cards
    {
        'filename': 'card-gestion-documental.jpg',
        'prompt': 'Professional office scene showing digital document management, modern workspace with computer screens displaying organized files and cloud storage interface, clean minimalist design, photorealistic, high quality'
    },
    {
        'filename': 'card-asesoria-fiscal-laboral.jpg',
        'prompt': 'Professional tax advisor working with financial documents and calculator, modern office setting, person reviewing tax forms and financial reports, warm lighting, photorealistic, professional atmosphere'
    },
    {
        'filename': 'card-asistente-ia.jpg',
        'prompt': 'Futuristic AI assistant interface on modern computer screen, digital automation concept, glowing neural network visualization, professional tech environment, photorealistic, blue and purple tones'
    },
    
    # Solution Carousel Cards
    {
        'filename': 'card-solucion-gestion-documental.jpg',
        'prompt': 'AI-powered document scanning and classification system, modern office technology, documents being processed with digital overlays showing OCR text recognition, photorealistic, clean professional look'
    },
    {
        'filename': 'card-solucion-asesoria-fiscal.jpg',
        'prompt': 'Tax compliance dashboard on computer screen showing calendar alerts and deadline tracking, professional accounting software interface, modern office desk setup, photorealistic'
    },
    {
        'filename': 'card-solucion-tareas-internas.jpg',
        'prompt': 'Modern task management board with priority labels and status tracking, digital kanban board on tablet device, professional workspace, photorealistic, organized and clean'
    },
    {
        'filename': 'card-solucion-portal-cliente.jpg',
        'prompt': 'Client portal interface on laptop screen showing document upload area and status tracking, modern web application design, professional business setting, photorealistic'
    },
    {
        'filename': 'card-solucion-mensajes-inteligentes.jpg',
        'prompt': 'Smart messaging system with AI-generated personalized emails on computer screen, professional communication interface, modern office environment, photorealistic, clean design'
    },
    {
        'filename': 'card-solucion-seguridad-cumplimiento.jpg',
        'prompt': 'Cybersecurity concept with digital shield and encryption visualization, secure data protection interface, modern technology environment, blue security tones, photorealistic'
    },
    
    # Target Audience Cards
    {
        'filename': 'card-gestorias-familiares.jpg',
        'prompt': 'Family-run accounting firm office, warm professional environment, team of accountants working together, traditional yet modern office space, photorealistic, welcoming atmosphere'
    },
    {
        'filename': 'card-asesores-fiscales.jpg',
        'prompt': 'Professional tax advisor consulting with client, modern office meeting, financial documents on desk, professional business attire, photorealistic, trustworthy atmosphere'
    },
    {
        'filename': 'card-autonomos.jpg',
        'prompt': 'Freelancer working from modern home office, laptop with financial management software, organized workspace, natural lighting, photorealistic, productive atmosphere'
    },
    {
        'filename': 'card-pequenas-empresas.jpg',
        'prompt': 'Small business owner managing documents and finances, modern small office environment, professional yet cozy workspace, photorealistic, entrepreneurial spirit'
    },
    {
        'filename': 'card-asociaciones.jpg',
        'prompt': 'Professional association meeting room, team collaboration on document management, modern conference setting, diverse group working together, photorealistic'
    },
    {
        'filename': 'card-profesionales.jpg',
        'prompt': 'Independent professional working efficiently with digital tools, modern minimalist workspace, laptop and organized documents, natural light, photorealistic, focused atmosphere'
    },
    
    # How It Works Steps
    {
        'filename': 'card-paso-01-subir-documentos.jpg',
        'prompt': 'Person dragging and dropping documents into cloud storage interface on computer screen, modern file upload concept, clean digital workspace, photorealistic, intuitive design'
    },
    {
        'filename': 'card-paso-02-revisar.jpg',
        'prompt': 'Professional reviewing AI-extracted data with confidence indicators on screen, data verification interface with checkmarks and accuracy scores, modern office, photorealistic'
    },
    {
        'filename': 'card-paso-03-automatizar.jpg',
        'prompt': 'Automated task generation system in action, digital workflow visualization with connected processes, modern technology concept, photorealistic, efficiency focused'
    },
    {
        'filename': 'card-paso-04-cumplir-plazos.jpg',
        'prompt': 'Calendar notification system showing upcoming deadlines and reminders, professional scheduling interface, organized timeline view, modern office setting, photorealistic'
    }
]

def generate_image(filename, prompt, seed=42):
    """Generate image using Pollinations.ai"""
    url = f"{BASE_URL}{requests.utils.quote(prompt)}?width=1024&height=768&seed={seed}&nologo=true"
    
    filepath = os.path.join(OUTPUT_DIR, filename)
    
    try:
        print(f"Generating: {filename}")
        response = requests.get(url, timeout=120)
        
        if response.status_code == 200:
            with open(filepath, 'wb') as f:
                f.write(response.content)
            print(f"  [OK] Saved: {filepath} ({len(response.content)} bytes)")
            return True
        else:
            print(f"  [ERR] HTTP {response.status_code}")
            return False
    except Exception as e:
        print(f"  [ERR] {str(e)}")
        return False

# Generate all images
print("Generating realistic AI images for all cards...")
print(f"Output directory: {OUTPUT_DIR}")
print("-" * 60)

success_count = 0
for i, card in enumerate(cards, 1):
    print(f"\n[{i}/{len(cards)}] {card['filename']}")
    if generate_image(card['filename'], card['prompt'], seed=i):
        success_count += 1
    # Add delay to avoid rate limiting
    if i < len(cards):
        time.sleep(2)

print("\n" + "=" * 60)
print(f"Successfully generated {success_count}/{len(cards)} images!")
print("=" * 60)
