from PIL import Image, ImageDraw, ImageFont
import os
import random

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'public')
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Color palettes for different card types
PALETTES = {
    'service': [
        (['#667eea', '#764ba2'], 'Gestión Documental'),
        (['#f093fb', '#f5576c'], 'Asesoría Fiscal'),
        (['#4facfe', '#00f2fe'], 'Trámites'),
        (['#43e97b', '#38f9d7'], 'Asistente IA'),
    ],
    'solution': [
        (['#fa709a', '#fee140'], 'Gestión OCR'),
        (['#a18cd1', '#fbc2eb'], 'Asesoría Fiscal'),
        (['#ffecd2', '#fcb69f'], 'Tareas'),
        (['#ff9a9e', '#fad0c4'], 'Portal'),
        (['#84fab0', '#8fd3f4'], 'Mensajes'),
        (['#667eea', '#764ba2'], 'Seguridad'),
    ],
    'steps': [
        (['#cfd9df', '#e2ebf0'], 'Subir'),
        (['#a1c4fd', '#c2e9fb'], 'Revisar'),
        (['#d4fc79', '#96e6a1'], 'Automatizar'),
        (['#84fab0', '#8fd3f4'], 'Plazos'),
    ],
    'audience': [
        (['#f093fb', '#f5576c'], 'Gestorías'),
        (['#667eea', '#764ba2'], 'Asesores'),
        (['#4facfe', '#00f2fe'], 'Autónomos'),
        (['#43e97b', '#38f9d7'], 'Empresas'),
        (['#fa709a', '#fee140'], 'Asociaciones'),
        (['#a18cd1', '#fbc2eb'], 'Profesionales'),
    ]
}

def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

def create_gradient(width, height, colors):
    img = Image.new('RGB', (width, height))
    draw = ImageDraw.Draw(img)
    c1, c2 = hex_to_rgb(colors[0]), hex_to_rgb(colors[1])
    
    for y in range(height):
        ratio = y / height
        r = int(c1[0] * (1 - ratio) + c2[0] * ratio)
        g = int(c1[1] * (1 - ratio) + c2[1] * ratio)
        b = int(c1[2] * (1 - ratio) + c2[2] * ratio)
        draw.line([(0, y), (width, y)], fill=(r, g, b))
    
    return img

def add_decorations(draw, width, height, seed_val):
    random.seed(seed_val)
    
    # Add floating circles
    for _ in range(6):
        x = random.randint(0, width)
        y = random.randint(0, height)
        r = random.randint(30, 80)
        alpha = random.randint(20, 50)
        draw.ellipse([x-r, y-r, x+r, y+r], fill=(255, 255, 255, alpha))
    
    # Add subtle grid pattern
    for i in range(0, width, 50):
        draw.line([(i, 0), (i, height)], fill=(255, 255, 255, 10), width=1)
    for i in range(0, height, 50):
        draw.line([(0, i), (width, i)], fill=(255, 255, 255, 10), width=1)

def add_icon(draw, icon_type, cx, cy, size, color):
    """Draw simple geometric icons"""
    if icon_type == 'document':
        draw.rectangle([cx-size//2, cy-size//2, cx+size//2, cy+size//2], outline=color, width=4)
        draw.line([cx-size//3, cy-size//3, cx+size//3, cy-size//3], fill=color, width=3)
        draw.line([cx-size//3, cy, cx+size//3, cy], fill=color, width=3)
        draw.line([cx-size//3, cy+size//3, cx+size//6, cy+size//3], fill=color, width=3)
    elif icon_type == 'shield':
        points = [
            (cx, cy-size//2),
            (cx+size//2, cy-size//4),
            (cx+size//2, cy+size//4),
            (cx, cy+size//2),
            (cx-size//2, cy+size//4),
            (cx-size//2, cy-size//4)
        ]
        draw.polygon(points, outline=color, width=4)
    elif icon_type == 'clock':
        draw.ellipse([cx-size//2, cy-size//2, cx+size//2, cy+size//2], outline=color, width=4)
        draw.line([cx, cy, cx, cy-size//3], fill=color, width=4)
        draw.line([cx, cy, cx+size//3, cy], fill=color, width=4)
    elif icon_type == 'sparkles':
        for angle in [0, 90, 180, 270]:
            import math
            rad = math.radians(angle)
            x1, y1 = cx + int(size//3 * math.cos(rad)), cy + int(size//3 * math.sin(rad))
            x2, y2 = cx + int(size//2 * math.cos(rad)), cy + int(size//2 * math.sin(rad))
            draw.line([x1, y1, x2, y2], fill=color, width=4)
        draw.ellipse([cx-size//4, cy-size//4, cx+size//4, cy+size//4], fill=color)
    elif icon_type == 'chart':
        draw.line([cx-size//2, cy+size//3, cx+size//2, cy+size//3], fill=color, width=4)
        draw.line([cx-size//2, cy+size//3, cx-size//2, cy-size//2], fill=color, width=4)
        draw.rectangle([cx-size//3, cy, cx-size//6, cy+size//3], fill=color)
        draw.rectangle([cx, cy-size//4, cx+size//6, cy+size//3], fill=color)
        draw.rectangle([cx+size//6, cy-size//2, cx+size//3, cy+size//3], fill=color)
    elif icon_type == 'users':
        draw.ellipse([cx-size//4, cy-size//3, cx+size//4, cy-size//6], fill=color)
        draw.arc([cx-size//3, cy-size//6, cx+size//3, cy+size//3], 0, 180, fill=color, width=4)
    elif icon_type == 'upload':
        draw.line([cx, cy+size//4, cx, cy-size//3], fill=color, width=4)
        draw.polygon([(cx-size//4, cy-size//6), (cx, cy-size//3), (cx+size//4, cy-size//6)], fill=color)
    elif icon_type == 'check':
        draw.ellipse([cx-size//3, cy-size//3, cx+size//3, cy+size//3], outline=color, width=4)
        draw.line([cx-size//4, cy, cx-size//12, cy+size//6], fill=color, width=4)
        draw.line([cx-size//12, cy+size//6, cx+size//4, cy-size//4], fill=color, width=4)
    elif icon_type == 'bot':
        draw.ellipse([cx-size//3, cy-size//3, cx+size//3, cy+size//4], outline=color, width=4)
        draw.ellipse([cx-size//4, cy-size//6, cx-size//8, cy], fill=color)
        draw.ellipse([cx+size//8, cy-size//6, cx+size//4, cy], fill=color)
    elif icon_type == 'workflow':
        draw.rectangle([cx-size//2, cy-size//2, cx-size//6, cy-size//6], outline=color, width=3)
        draw.rectangle([cx+size//6, cy-size//2, cx+size//2, cy-size//6], outline=color, width=3)
        draw.rectangle([cx-size//2, cy+size//6, cx-size//6, cy+size//2], outline=color, width=3)
        draw.rectangle([cx+size//6, cy+size//6, cx+size//2, cy+size//2], outline=color, width=3)
        draw.line([cx-size//6, cy-size//2, cx+size//6, cy-size//2], fill=color, width=3)
        draw.line([cx-size//6, cy+size//2, cx+size//6, cy+size//2], fill=color, width=3)
    elif icon_type == 'building':
        draw.rectangle([cx-size//3, cy-size//4, cx+size//3, cy+size//3], outline=color, width=4)
        draw.polygon([(cx-size//3, cy-size//4), (cx, cy-size//2), (cx+size//3, cy-size//4)], outline=color, width=3)
    elif icon_type == 'briefcase':
        draw.rectangle([cx-size//2, cy-size//4, cx+size//2, cy+size//3], outline=color, width=4)
        draw.arc([cx-size//4, cy-size//4, cx+size//4, cy-size//6], 180, 0, fill=color, width=3)
    elif icon_type == 'graduation':
        draw.polygon([(cx, cy-size//2), (cx+size//2, cy-size//4), (cx, cy), (cx-size//2, cy-size//4)], outline=color, width=3)
        draw.line([cx, cy, cx, cy+size//3], fill=color, width=3)
    elif icon_type == 'handshake':
        draw.line([cx-size//2, cy, cx-size//6, cy], fill=color, width=4)
        draw.line([cx+size//6, cy, cx+size//2, cy], fill=color, width=4)
        draw.ellipse([cx-size//8, cy-size//8, cx+size//8, cy+size//8], fill=color)
    elif icon_type == 'target':
        draw.ellipse([cx-size//2, cy-size//2, cx+size//2, cy+size//2], outline=color, width=3)
        draw.ellipse([cx-size//3, cy-size//3, cx+size//3, cy+size//3], outline=color, width=3)
        draw.ellipse([cx-size//6, cy-size//6, cx+size//6, cy+size//6], fill=color)
    elif icon_type == 'message':
        draw.rectangle([cx-size//2, cy-size//3, cx+size//2, cy+size//6], outline=color, width=4)
        draw.polygon([(cx-size//4, cy+size//6), (cx, cy+size//3), (cx+size//4, cy+size//6)], fill=color)
    elif icon_type == 'portal':
        draw.rectangle([cx-size//2, cy-size//2, cx+size//2, cy+size//2], outline=color, width=4)
        draw.line([cx-size//2, cy-size//4, cx+size//2, cy-size//4], fill=color, width=3)
        draw.ellipse([cx-size//4, cy, cx+size//4, cy+size//3], outline=color, width=3)
    elif icon_type == 'task':
        draw.rectangle([cx-size//2, cy-size//2, cx+size//2, cy+size//2], outline=color, width=4)
        draw.line([cx-size//3, cy-size//3, cx-size//6, cy-size//6], fill=color, width=4)
        draw.line([cx-size//6, cy-size//6, cx+size//6, cy-size//3], fill=color, width=4)
    elif icon_type == 'security':
        draw.polygon([
            (cx, cy-size//2), (cx+size//2, cy-size//4), (cx+size//2, cy+size//4),
            (cx, cy+size//2), (cx-size//2, cy+size//4), (cx-size//2, cy-size//4)
        ], outline=color, width=4)
        draw.line([cx-size//6, cy, cx, cy+size//6], fill=color, width=4)
        draw.line([cx, cy+size//6, cx+size//4, cy-size//6], fill=color, width=4)

# Define all cards
all_cards = [
    # Service Cards
    {'filename': 'card-gestion-documental.jpg', 'title': 'Gestión Documental', 'palette': PALETTES['service'][0], 'icon': 'document', 'icon_type': 'service'},
    {'filename': 'card-asesoria-fiscal-laboral.jpg', 'title': 'Asesoría Fiscal y Laboral', 'palette': PALETTES['service'][1], 'icon': 'shield', 'icon_type': 'service'},
    {'filename': 'card-tramites-administrativos.jpg', 'title': 'Trámites Administrativos', 'palette': PALETTES['service'][2], 'icon': 'clock', 'icon_type': 'service'},
    {'filename': 'card-asistente-ia.jpg', 'title': 'Asistente IA', 'palette': PALETTES['service'][3], 'icon': 'sparkles', 'icon_type': 'service'},
    
    # Solution Cards
    {'filename': 'card-solucion-gestion-documental.jpg', 'title': 'Gestión Documental OCR', 'palette': PALETTES['solution'][0], 'icon': 'document', 'icon_type': 'solution'},
    {'filename': 'card-solucion-asesoria-fiscal.jpg', 'title': 'Asesoría Fiscal', 'palette': PALETTES['solution'][1], 'icon': 'chart', 'icon_type': 'solution'},
    {'filename': 'card-solucion-tareas-internas.jpg', 'title': 'Tareas Internas', 'palette': PALETTES['solution'][2], 'icon': 'task', 'icon_type': 'solution'},
    {'filename': 'card-solucion-portal-cliente.jpg', 'title': 'Portal del Cliente', 'palette': PALETTES['solution'][3], 'icon': 'portal', 'icon_type': 'solution'},
    {'filename': 'card-solucion-mensajes-inteligentes.jpg', 'title': 'Mensajes Inteligentes', 'palette': PALETTES['solution'][4], 'icon': 'message', 'icon_type': 'solution'},
    {'filename': 'card-solucion-seguridad-cumplimiento.jpg', 'title': 'Seguridad y Cumplimiento', 'palette': PALETTES['solution'][5], 'icon': 'security', 'icon_type': 'solution'},
    
    # Steps Cards
    {'filename': 'card-paso-01-subir-documentos.jpg', 'title': 'Subir Documentos', 'palette': PALETTES['steps'][0], 'icon': 'upload', 'icon_type': 'steps'},
    {'filename': 'card-paso-02-revisar.jpg', 'title': 'Revisar con Confianza', 'palette': PALETTES['steps'][1], 'icon': 'check', 'icon_type': 'steps'},
    {'filename': 'card-paso-03-automatizar.jpg', 'title': 'Automatizar Tareas', 'palette': PALETTES['steps'][2], 'icon': 'bot', 'icon_type': 'steps'},
    {'filename': 'card-paso-04-cumplir-plazos.jpg', 'title': 'Cumplir Plazos', 'palette': PALETTES['steps'][3], 'icon': 'workflow', 'icon_type': 'steps'},
    
    # Audience Cards
    {'filename': 'card-gestorias-familiares.jpg', 'title': 'Gestorías Familiares', 'palette': PALETTES['audience'][0], 'icon': 'building', 'icon_type': 'audience'},
    {'filename': 'card-asesores-fiscales.jpg', 'title': 'Asesores Fiscales', 'palette': PALETTES['audience'][1], 'icon': 'briefcase', 'icon_type': 'audience'},
    {'filename': 'card-autonomos.jpg', 'title': 'Autónomos', 'palette': PALETTES['audience'][2], 'icon': 'users', 'icon_type': 'audience'},
    {'filename': 'card-pequenas-empresas.jpg', 'title': 'Pequeñas Empresas', 'palette': PALETTES['audience'][3], 'icon': 'building', 'icon_type': 'audience'},
    {'filename': 'card-asociaciones.jpg', 'title': 'Asociaciones', 'palette': PALETTES['audience'][4], 'icon': 'handshake', 'icon_type': 'audience'},
    {'filename': 'card-profesionales.jpg', 'title': 'Profesionales', 'palette': PALETTES['audience'][5], 'icon': 'target', 'icon_type': 'audience'},
]

print("=" * 60)
print("Generating high-resolution card images (1024x768)")
print("=" * 60)

WIDTH, HEIGHT = 1024, 768
ICON_SIZE = 120
ICON_COLOR = (255, 255, 255)

for i, card in enumerate(all_cards, 1):
    filepath = os.path.join(OUTPUT_DIR, card['filename'])
    
    # Skip if exists and large enough
    if os.path.exists(filepath) and os.path.getsize(filepath) > 50000:
        print(f"[{i}/{len(all_cards)}] SKIP: {card['filename']}")
        continue
    
    print(f"[{i}/{len(all_cards)}] Creating: {card['filename']}")
    
    # Create gradient background
    colors, _ = card['palette']
    img = create_gradient(WIDTH, HEIGHT, colors)
    draw = ImageDraw.Draw(img)
    
    # Add decorations
    seed_val = hash(card['filename']) % (2**32)
    add_decorations(draw, WIDTH, HEIGHT, seed_val)
    
    # Draw icon
    icon_cx = WIDTH // 2
    icon_cy = HEIGHT // 2 - 40
    add_icon(draw, card['icon'], icon_cx, icon_cy, ICON_SIZE, ICON_COLOR)
    
    # Add subtle border
    draw.rectangle([10, 10, WIDTH-10, HEIGHT-10], outline=(255, 255, 255, 80), width=3)
    
    # Save with high quality
    img.save(filepath, 'JPEG', quality=95)
    size = os.path.getsize(filepath)
    print(f"  [OK] {card['filename']} ({size} bytes)")

print("\n" + "=" * 60)
print(f"Generated {len(all_cards)} card images successfully!")
print("=" * 60)
