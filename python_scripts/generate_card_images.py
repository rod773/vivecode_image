from PIL import Image, ImageDraw, ImageFont
import os
import random

# Configuration
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'public')
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Image dimensions
WIDTH = 400
HEIGHT = 300

# Color themes for different sections
THEMES = {
    'service': {
        'bg_gradient': ['#667eea', '#764ba2'],
        'accent': '#ffffff',
        'icon_color': '#ffffff'
    },
    'solution': {
        'bg_gradient': ['#f093fb', '#f5576c'],
        'accent': '#ffffff',
        'icon_color': '#ffffff'
    },
    'audience': {
        'bg_gradient': ['#4facfe', '#00f2fe'],
        'accent': '#ffffff',
        'icon_color': '#ffffff'
    },
    'steps': {
        'bg_gradient': ['#43e97b', '#38f9d7'],
        'accent': '#ffffff',
        'icon_color': '#ffffff'
    }
}

def create_gradient_image(width, height, colors):
    """Create a gradient background image"""
    img = Image.new('RGB', (width, height))
    draw = ImageDraw.Draw(img)
    
    for y in range(height):
        ratio = y / height
        r = int(colors[0][0] * (1 - ratio) + colors[1][0] * ratio)
        g = int(colors[0][1] * (1 - ratio) + colors[1][1] * ratio)
        b = int(colors[0][2] * (1 - ratio) + colors[1][2] * ratio)
        draw.line([(0, y), (width, y)], fill=(r, g, b))
    
    return img

def hex_to_rgb(hex_color):
    """Convert hex color to RGB tuple"""
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

def draw_icon(draw, icon_type, cx, cy, size, color):
    """Draw various icons based on type"""
    if icon_type == 'document':
        # Document icon
        draw.rectangle([cx-size//2, cy-size//2, cx+size//2, cy+size//2], outline=color, width=3)
        draw.line([cx-size//4, cy-size//4, cx+size//4, cy-size//4], fill=color, width=2)
        draw.line([cx-size//4, cy, cx+size//4, cy], fill=color, width=2)
        draw.line([cx-size//4, cy+size//4, cx+size//8, cy+size//4], fill=color, width=2)
    
    elif icon_type == 'calculator':
        # Calculator icon
        draw.rectangle([cx-size//2, cy-size//2, cx+size//2, cy+size//2], outline=color, width=3)
        draw.rectangle([cx-size//3, cy-size//3, cx+size//3, cy-size//6], outline=color, width=2)
        for i in range(3):
            for j in range(3):
                x = cx - size//3 + j * size//4
                y = cy + j * size//6
                draw.ellipse([x-3, y-3, x+3, y+3], fill=color)
    
    elif icon_type == 'robot':
        # AI/Robot icon
        draw.ellipse([cx-size//3, cy-size//3, cx+size//3, cy+size//4], outline=color, width=3)
        draw.ellipse([cx-size//4, cy-size//6, cx-size//8, cy], fill=color)
        draw.ellipse([cx+size//8, cy-size//6, cx+size//4, cy], fill=color)
        draw.line([cx, cy+size//4, cx, cy+size//2], fill=color, width=2)
        draw.line([cx-size//4, cy+size//2, cx+size//4, cy+size//2], fill=color, width=2)
    
    elif icon_type == 'shield':
        # Security shield
        draw.polygon([
            (cx, cy-size//2),
            (cx+size//2, cy-size//4),
            (cx+size//2, cy+size//4),
            (cx, cy+size//2),
            (cx-size//2, cy+size//4),
            (cx-size//2, cy-size//4)
        ], outline=color, width=3)
        draw.line([cx-size//6, cy, cx, cy+size//6], fill=color, width=3)
        draw.line([cx, cy+size//6, cx+size//4, cy-size//6], fill=color, width=3)
    
    elif icon_type == 'users':
        # Users/people icon
        draw.ellipse([cx-size//4, cy-size//3, cx+size//4, cy-size//6], fill=color)
        draw.arc([cx-size//3, cy-size//6, cx+size//3, cy+size//3], 0, 180, fill=color, width=3)
        draw.ellipse([cx+size//6, cy-size//4, cx+size//3, cy-size//8], fill=color)
        draw.arc([cx+size//8, cy-size//8, cx+size//2, cy+size//4], 0, 180, fill=color, width=2)
    
    elif icon_type == 'chart':
        # Chart/graph icon
        draw.line([cx-size//2, cy+size//3, cx+size//2, cy+size//3], fill=color, width=3)
        draw.line([cx-size//2, cy+size//3, cx-size//2, cy-size//2], fill=color, width=3)
        draw.rectangle([cx-size//3, cy, cx-size//6, cy+size//3], fill=color)
        draw.rectangle([cx, cy-size//4, cx+size//6, cy+size//3], fill=color)
        draw.rectangle([cx+size//6, cy-size//2, cx+size//3, cy+size//3], fill=color)
    
    elif icon_type == 'message':
        # Message/chat icon
        draw.rectangle([cx-size//2, cy-size//3, cx+size//2, cy+size//6], outline=color, width=3)
        draw.polygon([
            (cx-size//4, cy+size//6),
            (cx, cy+size//3),
            (cx+size//4, cy+size//6)
        ], fill=color)
        draw.line([cx-size//3, cy-size//6, cx+size//3, cy-size//6], fill=color, width=2)
        draw.line([cx-size//3, cy, cx+size//6, cy], fill=color, width=2)
    
    elif icon_type == 'portal':
        # Portal/web icon
        draw.rectangle([cx-size//2, cy-size//2, cx+size//2, cy+size//2], outline=color, width=3)
        draw.line([cx-size//2, cy-size//4, cx+size//2, cy-size//4], fill=color, width=2)
        draw.line([cx, cy-size//4, cx, cy+size//2], fill=color, width=2)
        draw.ellipse([cx-size//4, cy, cx+size//4, cy+size//3], outline=color, width=2)
    
    elif icon_type == 'task':
        # Task/checklist icon
        draw.rectangle([cx-size//2, cy-size//2, cx+size//2, cy+size//2], outline=color, width=3)
        draw.line([cx-size//3, cy-size//3, cx-size//6, cy-size//6], fill=color, width=3)
        draw.line([cx-size//6, cy-size//6, cx+size//6, cy-size//3], fill=color, width=3)
        draw.line([cx-size//3, cy, cx+size//3, cy], fill=color, width=2)
        draw.line([cx-size//3, cy+size//4, cx+size//3, cy+size//4], fill=color, width=2)
    
    elif icon_type == 'upload':
        # Upload icon
        draw.line([cx, cy+size//4, cx, cy-size//3], fill=color, width=3)
        draw.polygon([
            (cx-size//4, cy-size//6),
            (cx, cy-size//3),
            (cx+size//4, cy-size//6)
        ], fill=color)
        draw.arc([cx-size//3, cy-size//6, cx+size//3, cy+size//3], 180, 0, fill=color, width=3)
    
    elif icon_type == 'check':
        # Check/verify icon
        draw.ellipse([cx-size//3, cy-size//3, cx+size//3, cy+size//3], outline=color, width=3)
        draw.line([cx-size//4, cy, cx-size//12, cy+size//6], fill=color, width=3)
        draw.line([cx-size//12, cy+size//6, cx+size//4, cy-size//4], fill=color, width=3)
    
    elif icon_type == 'automation':
        # Automation/gears icon
        draw.ellipse([cx-size//4, cy-size//4, cx+size//4, cy+size//4], outline=color, width=3)
        for angle in [0, 45, 90, 135, 180, 225, 270, 315]:
            import math
            rad = math.radians(angle)
            x1 = cx + int(size//3 * math.cos(rad))
            y1 = cy + int(size//3 * math.sin(rad))
            x2 = cx + int(size//2 * math.cos(rad))
            y2 = cy + int(size//2 * math.sin(rad))
            draw.line([x1, y1, x2, y2], fill=color, width=2)
    
    elif icon_type == 'deadline':
        # Deadline/clock icon
        draw.ellipse([cx-size//3, cy-size//3, cx+size//3, cy+size//3], outline=color, width=3)
        draw.line([cx, cy, cx, cy-size//4], fill=color, width=3)
        draw.line([cx, cy, cx+size//4, cy], fill=color, width=3)
        draw.ellipse([cx-2, cy-2, cx+2, cy+2], fill=color)
    
    elif icon_type == 'family':
        # Family business icon
        draw.ellipse([cx-size//4, cy-size//3, cx+size//4, cy-size//6], fill=color)
        draw.arc([cx-size//3, cy-size//6, cx+size//3, cy+size//3], 0, 180, fill=color, width=3)
        draw.rectangle([cx-size//6, cy-size//5, cx+size//6, cy+size//6], outline=color, width=2)
    
    elif icon_type == 'freelance':
        # Freelancer icon
        draw.ellipse([cx-size//4, cy-size//3, cx+size//4, cy-size//6], fill=color)
        draw.arc([cx-size//3, cy-size//6, cx+size//3, cy+size//3], 0, 180, fill=color, width=3)
        draw.line([cx+size//4, cy-size//6, cx+size//3, cy-size//3], fill=color, width=2)
        draw.line([cx+size//3, cy-size//3, cx+size//2, cy-size//4], fill=color, width=2)
    
    elif icon_type == 'business':
        # Small business icon
        draw.rectangle([cx-size//3, cy-size//4, cx+size//3, cy+size//3], outline=color, width=3)
        draw.polygon([
            (cx-size//3, cy-size//4),
            (cx, cy-size//2),
            (cx+size//3, cy-size//4)
        ], outline=color, width=2)
        draw.rectangle([cx-size//6, cy, cx+size//6, cy+size//3], outline=color, width=2)
    
    elif icon_type == 'association':
        # Association/group icon
        for i in range(3):
            x_offset = (i - 1) * size//4
            draw.ellipse([cx+x_offset-size//6, cy-size//3, cx+x_offset+size//6, cy-size//6], fill=color)
            draw.arc([cx+x_offset-size//4, cy-size//6, cx+x_offset+size//4, cy+size//3], 0, 180, fill=color, width=2)
    
    elif icon_type == 'professional':
        # Professional icon
        draw.ellipse([cx-size//4, cy-size//3, cx+size//4, cy-size//6], fill=color)
        draw.arc([cx-size//3, cy-size//6, cx+size//3, cy+size//3], 0, 180, fill=color, width=3)
        draw.rectangle([cx-size//5, cy-size//4, cx+size//5, cy], outline=color, width=2)

def generate_card_image(title, icon_type, theme, filename):
    """Generate a card image with gradient, icon, and decorative elements"""
    theme_colors = THEMES[theme]
    bg_colors = [hex_to_rgb(c) for c in theme_colors['bg_gradient']]
    icon_color = hex_to_rgb(theme_colors['icon_color'])
    
    # Create gradient background
    img = create_gradient_image(WIDTH, HEIGHT, bg_colors)
    draw = ImageDraw.Draw(img)
    
    # Add decorative circles
    random.seed(hash(title) % (2**32))
    for _ in range(5):
        x = random.randint(0, WIDTH)
        y = random.randint(0, HEIGHT)
        r = random.randint(20, 60)
        alpha = random.randint(20, 60)
        color = (*icon_color, alpha)
        draw.ellipse([x-r, y-r, x+r, y+r], fill=color)
    
    # Draw main icon
    icon_size = 80
    draw_icon(draw, icon_type, WIDTH//2, HEIGHT//2 - 20, icon_size, icon_color)
    
    # Add subtle border
    draw.rectangle([5, 5, WIDTH-5, HEIGHT-5], outline=(*icon_color, 100), width=2)
    
    # Save image
    filepath = os.path.join(OUTPUT_DIR, filename)
    img.save(filepath, 'JPEG', quality=95)
    print(f"Created: {filepath}")
    return filepath

# Define all cards with their properties
cards = [
    # Service Cards
    {
        'title': 'Gestión Documental',
        'icon': 'document',
        'theme': 'service',
        'filename': 'card-gestion-documental.jpg'
    },
    {
        'title': 'Asesoría Fiscal y Laboral',
        'icon': 'calculator',
        'theme': 'service',
        'filename': 'card-asesoria-fiscal-laboral.jpg'
    },
    {
        'title': 'Asistente IA',
        'icon': 'robot',
        'theme': 'service',
        'filename': 'card-asistente-ia.jpg'
    },
    
    # Solution Carousel Cards
    {
        'title': 'Gestión Documental OCR',
        'icon': 'document',
        'theme': 'solution',
        'filename': 'card-solucion-gestion-documental.jpg'
    },
    {
        'title': 'Asesoría Fiscal',
        'icon': 'calculator',
        'theme': 'solution',
        'filename': 'card-solucion-asesoria-fiscal.jpg'
    },
    {
        'title': 'Tareas Internas',
        'icon': 'task',
        'theme': 'solution',
        'filename': 'card-solucion-tareas-internas.jpg'
    },
    {
        'title': 'Portal del Cliente',
        'icon': 'portal',
        'theme': 'solution',
        'filename': 'card-solucion-portal-cliente.jpg'
    },
    {
        'title': 'Mensajes Inteligentes',
        'icon': 'message',
        'theme': 'solution',
        'filename': 'card-solucion-mensajes-inteligentes.jpg'
    },
    {
        'title': 'Seguridad y Cumplimiento',
        'icon': 'shield',
        'theme': 'solution',
        'filename': 'card-solucion-seguridad-cumplimiento.jpg'
    },
    
    # Target Audience Cards
    {
        'title': 'Gestorías Familiares',
        'icon': 'family',
        'theme': 'audience',
        'filename': 'card-gestorias-familiares.jpg'
    },
    {
        'title': 'Asesores Fiscales',
        'icon': 'calculator',
        'theme': 'audience',
        'filename': 'card-asesores-fiscales.jpg'
    },
    {
        'title': 'Autónomos',
        'icon': 'freelance',
        'theme': 'audience',
        'filename': 'card-autonomos.jpg'
    },
    {
        'title': 'Pequeñas Empresas',
        'icon': 'business',
        'theme': 'audience',
        'filename': 'card-pequenas-empresas.jpg'
    },
    {
        'title': 'Asociaciones',
        'icon': 'association',
        'theme': 'audience',
        'filename': 'card-asociaciones.jpg'
    },
    {
        'title': 'Profesionales',
        'icon': 'professional',
        'theme': 'audience',
        'filename': 'card-profesionales.jpg'
    },
    
    # How It Works Steps
    {
        'title': 'Paso 01 - Subir Documentos',
        'icon': 'upload',
        'theme': 'steps',
        'filename': 'card-paso-01-subir-documentos.jpg'
    },
    {
        'title': 'Paso 02 - Revisar con Confianza',
        'icon': 'check',
        'theme': 'steps',
        'filename': 'card-paso-02-revisar.jpg'
    },
    {
        'title': 'Paso 03 - Automatizar Tareas',
        'icon': 'automation',
        'theme': 'steps',
        'filename': 'card-paso-03-automatizar.jpg'
    },
    {
        'title': 'Paso 04 - Cumplir Plazos',
        'icon': 'deadline',
        'theme': 'steps',
        'filename': 'card-paso-04-cumplir-plazos.jpg'
    }
]

# Generate all card images
print("Generating card images...")
print(f"Output directory: {OUTPUT_DIR}")
print("-" * 50)

for card in cards:
    generate_card_image(
        card['title'],
        card['icon'],
        card['theme'],
        card['filename']
    )

print("-" * 50)
print(f"Successfully generated {len(cards)} card images!")
