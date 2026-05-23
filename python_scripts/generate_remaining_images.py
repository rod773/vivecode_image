import requests
import os
import time
import random

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'public')
os.makedirs(OUTPUT_DIR, exist_ok=True)

BASE_URL = "https://image.pollinations.ai/prompt/"

cards = [
    {
        'filename': 'card-gestion-documental.jpg',
        'prompt': 'Modern professional office workspace showing a clean wooden desk with a large computer monitor displaying a document management software interface with folders and files organized neatly, a stack of neatly arranged paper documents to one side, a coffee cup, soft natural window light, photorealistic architectural photography style, high detail, 4K quality'
    },
    {
        'filename': 'card-asesoria-fiscal-laboral.jpg',
        'prompt': 'Professional Spanish tax advisor sitting at a modern office desk reviewing financial documents and tax forms, calculator and laptop open on desk showing spreadsheets, warm office lighting, professional business attire, realistic photography style, detailed environment with bookshelves in background'
    },
    {
        'filename': 'card-asistente-ia.jpg',
        'prompt': 'Futuristic but realistic AI assistant concept: a modern laptop on a sleek desk displaying an intelligent chat interface with glowing blue conversation bubbles, subtle holographic neural network visualization floating above screen, dark professional office environment with ambient blue lighting, photorealistic, cinematic quality'
    },
    {
        'filename': 'card-solucion-gestion-documental.jpg',
        'prompt': 'AI-powered document scanning in action: a modern flatbed scanner with a document being scanned, computer monitor in background showing OCR text recognition interface with highlighted extracted data fields, professional office setting, realistic product photography style, clean and modern'
    },
    {
        'filename': 'card-solucion-asesoria-fiscal.jpg',
        'prompt': 'Professional tax compliance dashboard on a large computer monitor showing a calendar with highlighted deadline dates, notification panels for IVA and IRPF obligations, modern accounting office desk with organized papers and a professional planner, realistic office photography, detailed and authentic'
    },
    {
        'filename': 'card-solucion-tareas-internas.jpg',
        'prompt': 'Modern digital task management board displayed on a tablet device showing a kanban-style interface with columns labeled Pendiente En Progreso Completada, color-coded priority cards, professional workspace with notebook and pen beside it, realistic photography, clean minimalist office aesthetic'
    },
    {
        'filename': 'card-solucion-portal-cliente.jpg',
        'prompt': 'Client self-service portal displayed on a modern laptop screen showing a document upload area with drag-and-drop zone, client dashboard with status indicators for ongoing procedures, professional business setting with soft natural lighting, realistic web design mockup photography'
    },
    {
        'filename': 'card-solucion-mensajes-inteligentes.jpg',
        'prompt': 'Smart email composition interface on a computer monitor showing AI-generated personalized client messages in Spanish, professional email client with template suggestions, modern office desk with a smartphone displaying notification, realistic photography, warm professional lighting'
    },
    {
        'filename': 'card-solucion-seguridad-cumplimiento.jpg',
        'prompt': 'Cybersecurity and data protection concept: a modern office server rack with green status lights in the background, foreground showing a tablet displaying encryption status and RGPD compliance checklist with green checkmarks, professional IT security environment, realistic photography, blue and green tones'
    },
    {
        'filename': 'card-gestorias-familiares.jpg',
        'prompt': 'Warm and inviting family-run accounting firm office interior: two generations of accountants working together at adjacent desks, traditional wooden furniture mixed with modern computers, family photos on shelves, warm ambient lighting, welcoming professional atmosphere, realistic interior photography'
    },
    {
        'filename': 'card-asesores-fiscales.jpg',
        'prompt': 'Professional tax advisor in a modern consultation meeting with a client across a glass desk, financial documents and a tablet spread between them, large window with city view in background, professional business attire, realistic corporate photography style, natural daylight'
    },
    {
        'filename': 'card-autonomos.jpg',
        'prompt': 'Spanish freelancer working from a bright modern home office: young professional at a standing desk with dual monitors showing invoicing software and tax calendar, organized workspace with plants and natural light from large window, realistic lifestyle photography, productive and modern atmosphere'
    },
    {
        'filename': 'card-pequenas-empresas.jpg',
        'prompt': 'Small business owner managing their company finances in a cozy modern office: person at a desk with laptop showing accounting dashboard, small team visible in background through glass partition, warm professional environment with motivational posters and organized shelves, realistic photography'
    },
    {
        'filename': 'card-asociaciones.jpg',
        'prompt': 'Professional association board meeting in a modern conference room: diverse group of professionals around a large table reviewing documents and digital presentations, large screen displaying membership statistics, professional corporate environment, realistic business photography, natural lighting'
    },
    {
        'filename': 'card-profesionales.jpg',
        'prompt': 'Independent professional consultant working efficiently in a minimalist modern workspace: sleek desk with laptop showing project management software, organized document folders, large window with natural light, professional yet personal atmosphere with a small plant and coffee cup, realistic photography'
    },
    {
        'filename': 'card-paso-01-subir-documentos.jpg',
        'prompt': 'Close-up of a person hand dragging a paper invoice toward a computer screen showing a cloud upload interface with a large upload arrow icon, modern workspace with keyboard and mouse visible, clean and intuitive user experience concept, realistic photography, bright professional lighting'
    },
    {
        'filename': 'card-paso-02-revisar.jpg',
        'prompt': 'Professional accountant carefully reviewing AI-extracted data on a large monitor: screen shows a scanned document side-by-side with extracted fields highlighted in green with confidence percentage scores, person pointing at screen with a pen, realistic office scene, focused and analytical atmosphere'
    },
    {
        'filename': 'card-paso-03-automatizar.jpg',
        'prompt': 'Automated workflow visualization on a computer monitor: interconnected process nodes showing document classification leading to task creation and alert generation, digital flow diagram with animated-style connections, modern tech office environment, realistic photography with subtle blue lighting accents'
    },
    {
        'filename': 'card-paso-04-cumplir-plazos.jpg',
        'prompt': 'Professional calendar and deadline management system: large wall calendar in a modern office with important tax dates highlighted in blue, computer monitor beside it showing automated reminder notifications and upcoming deadline alerts, organized and professional atmosphere, realistic photography, cool blue and neutral tones, no red or pink colors'
    },
    {
        'filename': 'card-tramites-administrativos.jpg',
        'prompt': 'Spanish administrative procedures desk: professional handling official government forms and paperwork, visible Spanish administrative documents with official stamps, organized filing system with labeled folders, modern government office aesthetic, realistic photography, professional and trustworthy atmosphere'
    },
]

def generate_image(filename, prompt, seed=42):
    filepath = os.path.join(OUTPUT_DIR, filename)

    if os.path.exists(filepath):
        print(f"  [SKIP] Already exists: {filename}")
        return True

    url = f"{BASE_URL}{requests.utils.quote(prompt)}?width=2048&height=1536&seed={seed}&nologo=true&model=flux-realism&nocache={int(time.time())}"

    try:
        print(f"  [GEN] {filename}")
        response = requests.get(url, timeout=300)

        if response.status_code == 200 and len(response.content) > 50000:
            with open(filepath, 'wb') as f:
                f.write(response.content)
            print(f"  [OK] {filename} ({len(response.content)} bytes)")
            return True
        else:
            print(f"  [ERR] HTTP {response.status_code} or small file ({len(response.content)} bytes)")
            if os.path.exists(filepath):
                os.remove(filepath)
            return False
    except Exception as e:
        print(f"  [ERR] {str(e)}")
        return False

print("Generating high-quality realistic card images...")
print("-" * 50)

success = 0
failed = 0
for i, card in enumerate(cards, 1):
    print(f"[{i}/{len(cards)}] {card['filename']}")
    result = generate_image(card['filename'], card['prompt'], seed=random.randint(1000, 9999))
    if result:
        success += 1
    else:
        failed += 1
        print(f"  [RETRY] Attempting {card['filename']} again...")
        time.sleep(3)
        generate_image(card['filename'], card['prompt'], seed=random.randint(1000, 9999))
    time.sleep(3)

print("-" * 50)
print(f"Done! Success: {success}, Failed: {failed}")
