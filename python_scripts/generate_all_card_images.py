import requests
import os
import time

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'public')
os.makedirs(OUTPUT_DIR, exist_ok=True)

BASE_URL = "https://image.pollinations.ai/prompt/"

# All 20 cards with titles and detailed prompts
cards = [
    # Service Cards (4)
    {
        'filename': 'card-gestion-documental.jpg',
        'title': 'Gestión Documental',
        'prompt': 'Modern office workspace with digital document management system, computer screens showing organized cloud storage folders and files, professional business environment, clean minimalist design, photorealistic photography style, natural lighting'
    },
    {
        'filename': 'card-asesoria-fiscal-laboral.jpg',
        'title': 'Asesoría Fiscal y Laboral',
        'prompt': 'Professional tax advisor reviewing financial documents and tax forms at modern office desk, calculator and financial reports visible, warm professional lighting, photorealistic photography style, business atmosphere'
    },
    {
        'filename': 'card-tramites-administrativos.jpg',
        'title': 'Trámites Administrativos',
        'prompt': 'Government administrative office setting with official documents and forms, professional paperwork processing, modern bureaucracy environment, clean organized desk with official stamps and documents, photorealistic photography style'
    },
    {
        'filename': 'card-asistente-ia.jpg',
        'title': 'Asistente IA',
        'prompt': 'Futuristic AI assistant interface on sleek computer monitor, glowing neural network visualization, digital automation concept, modern technology workspace with holographic elements, photorealistic photography style, blue and purple tones'
    },
    
    # Solution Cards (6)
    {
        'filename': 'card-solucion-gestion-documental.jpg',
        'title': 'Gestión Documental OCR',
        'prompt': 'AI-powered document scanning system processing papers with digital overlay showing text recognition, modern office technology setup, scanner with glowing interface elements, photorealistic photography style, professional tech environment'
    },
    {
        'filename': 'card-solucion-asesoria-fiscal.jpg',
        'title': 'Asesoría Fiscal',
        'prompt': 'Tax compliance dashboard on large monitor showing calendar with deadline alerts and tax obligations tracking, professional accounting software interface, modern office desk with multiple screens, photorealistic photography style'
    },
    {
        'filename': 'card-solucion-tareas-internas.jpg',
        'title': 'Tareas Internas',
        'prompt': 'Digital task management board on tablet device showing priority labels and status tracking, modern kanban interface with urgent pending completed columns, professional workspace setting, photorealistic photography style'
    },
    {
        'filename': 'card-solucion-portal-cliente.jpg',
        'title': 'Portal del Cliente',
        'prompt': 'Client portal web application on laptop screen showing document upload area and status tracking dashboard, modern user interface design, professional business environment, photorealistic photography style'
    },
    {
        'filename': 'card-solucion-mensajes-inteligentes.jpg',
        'title': 'Mensajes Inteligentes',
        'prompt': 'Smart messaging system interface on computer screen showing AI-generated personalized email drafts, professional communication platform, modern office environment with clean design, photorealistic photography style'
    },
    {
        'filename': 'card-solucion-seguridad-cumplimiento.jpg',
        'title': 'Seguridad y Cumplimiento',
        'prompt': 'Cybersecurity concept with digital shield protection visualization and encryption graphics, secure data protection interface on monitor, modern technology environment with blue security tones, photorealistic photography style'
    },
    
    # Steps Cards (4)
    {
        'filename': 'card-paso-01-subir-documentos.jpg',
        'title': 'Subir Documentos',
        'prompt': 'Person hand dragging and dropping digital documents into cloud storage folder on computer screen, modern file upload interface concept, clean digital workspace with intuitive design, photorealistic photography style'
    },
    {
        'filename': 'card-paso-02-revisar.jpg',
        'title': 'Revisar con Confianza',
        'prompt': 'Professional person reviewing AI-extracted data on screen with confidence indicators and checkmarks, data verification interface showing accuracy scores, modern office environment, photorealistic photography style'
    },
    {
        'filename': 'card-paso-03-automatizar.jpg',
        'title': 'Automatizar Tareas',
        'prompt': 'Automated workflow system visualization with connected digital processes and task generation, modern technology concept with flowing data streams, professional tech environment, photorealistic photography style'
    },
    {
        'filename': 'card-paso-04-cumplir-plazos.jpg',
        'title': 'Cumplir Plazos',
        'prompt': 'Calendar notification system on screen showing upcoming deadlines and reminder alerts, professional scheduling interface with organized timeline view, modern office setting, photorealistic photography style'
    },
    
    # Audience Cards (6)
    {
        'filename': 'card-gestorias-familiares.jpg',
        'title': 'Gestorías Familiares',
        'prompt': 'Family-run accounting firm office with warm professional atmosphere, team of accountants collaborating at modern workspace, traditional yet contemporary office design, welcoming environment, photorealistic photography style'
    },
    {
        'filename': 'card-asesores-fiscales.jpg',
        'title': 'Asesores Fiscales',
        'prompt': 'Professional tax advisor consulting with client in modern office meeting room, financial documents spread on desk, professional business attire, trustworthy atmosphere, photorealistic photography style'
    },
    {
        'filename': 'card-autonomos.jpg',
        'title': 'Autónomos',
        'prompt': 'Freelancer working from modern home office setup with laptop showing financial management software, organized workspace with natural lighting, productive atmosphere, photorealistic photography style'
    },
    {
        'filename': 'card-pequenas-empresas.jpg',
        'title': 'Pequeñas Empresas',
        'prompt': 'Small business owner managing documents and finances at modern office desk, professional yet cozy workspace environment, entrepreneurial spirit, photorealistic photography style'
    },
    {
        'filename': 'card-asociaciones.jpg',
        'title': 'Asociaciones',
        'prompt': 'Professional association meeting room with diverse team collaborating on document management project, modern conference setting with large table and screens, photorealistic photography style'
    },
    {
        'filename': 'card-profesionales.jpg',
        'title': 'Profesionales',
        'prompt': 'Independent professional working efficiently with digital tools at modern minimalist workspace, laptop and organized documents on clean desk, natural light from window, focused atmosphere, photorealistic photography style'
    }
]

def generate_image(filename, prompt, seed):
    filepath = os.path.join(OUTPUT_DIR, filename)
    
    # Check if already exists with good size
    if os.path.exists(filepath) and os.path.getsize(filepath) > 50000:
        print(f"  [SKIP] {filename} (exists)")
        return True
    
    url = f"{BASE_URL}{requests.utils.quote(prompt)}?width=1024&height=768&seed={seed}&nologo=true"
    
    try:
        print(f"  [GEN] {filename}...")
        response = requests.get(url, timeout=180)
        
        if response.status_code == 200 and len(response.content) > 10000:
            with open(filepath, 'wb') as f:
                f.write(response.content)
            print(f"  [OK] {filename} ({len(response.content)} bytes)")
            return True
        else:
            print(f"  [ERR] HTTP {response.status_code}: {filename}")
            return False
    except Exception as e:
        print(f"  [ERR] {filename}: {str(e)}")
        return False

print("=" * 60)
print("Generating high-resolution card images (1024x768)")
print("=" * 60)

success = 0
failed = 0
skipped = 0

for i, card in enumerate(cards, 1):
    print(f"\n[{i}/{len(cards)}] {card['title']}")
    result = generate_image(card['filename'], card['prompt'], seed=100 + i)
    
    if result:
        if os.path.exists(os.path.join(OUTPUT_DIR, card['filename'])) and os.path.getsize(os.path.join(OUTPUT_DIR, card['filename'])) > 50000:
            success += 1
        else:
            skipped += 1
    else:
        failed += 1
    
    # Rate limiting delay
    if i < len(cards):
        time.sleep(3)

print("\n" + "=" * 60)
print(f"Results: {success} generated, {skipped} skipped, {failed} failed")
print("=" * 60)
