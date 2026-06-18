import os
from flask import Flask, render_template_string, url_for

app = Flask(__name__)

# --- CONFIGURATION & DIRECTORIES ---
STATIC_FOLDER = 'static'
MODELS_FOLDER = os.path.join(STATIC_FOLDER, 'models')
IMAGES_FOLDER = os.path.join(STATIC_FOLDER, 'images')

# Ensure directories exist
os.makedirs(MODELS_FOLDER, exist_ok=True)
os.makedirs(IMAGES_FOLDER, exist_ok=True)

# --- UPDATE YOUR YOUTUBE REELS HERE ---
REELS = [
    {
        "title": "God's mervellous wonderful landscape",
        "url": "https://youtube.com/shorts/j-gS5rnkojw",
        "description": "God's mervellous wonderful landscape"
    },
    {
        "title": "nature and wild life",
        "url": "https://youtube.com/shorts/wrbLQPlxgtc",
        "description": "nature and wild life from up view"
    },
    {
        "title": "Joyful moments",
        "url": "https://youtube.com/shorts/XZGuRECyBuA",
        "description": "Joyful moments captured."
    },
    {
        "title": "wild life #anatomy #smartphone",
        "url": "https://youtube.com/shorts/Ka9wvwkhAX8",
        "description": "wild life"
    },
    
    {
        "title": "nature reels",
        "url": "https://youtube.com/shorts/U_FUaspzsgc",
        "description": "nature life"
    },
    {
        "title": "iblood",
        "url": "https://youtube.com/shorts/7r6tZEGs8wE",
        "description": "Video of ibood #gemma4 hackathon"
    },
    {
        "title": "Herbal point",
        "url": "https://youtube.com/shorts/uHEKYUIFxKQ",
        "description": "Demo Video"
    }
,
    {
        "title": "Plastic Hunt",
        "url": "https://youtube.com/shorts/TTb8J0-M1NU",
        "description": "Dive into 'Plastic Hunt,' an eco-conscious adventure where your mission is to clean up the planet, one plastic bottle at a time! Join players worldwide in this thrilling simulator game, designed to promote environmental awareness and action. Navigate through various landscapes, collect as many plastic bottles as you can, and compete for high scores while doing your part for the Earth. Every bottle you pick up in-game symbolizes a pledge to protect our environment, aligning with Sustainable Development Goal 3 for a healthier, more sustainable future. Are you ready to take on the challenge and become a champion for change? Play 'Plastic Hunt' now and start making a difference!"
    }
,
    {
        "title": "Upperhand 3 Hooks Reel",
        "url": "https://youtube.com/shorts/Tp_DjikGScA",
        "description": "Dive into 3 hooks of videography !"
    }

]

def get_3d_models():
    """Dynamically scans static/models/ for .glb files"""
    if not os.path.exists(MODELS_FOLDER):
        return []
    return [f for f in os.listdir(MODELS_FOLDER) if f.lower().endswith('.glb')]

def get_images():
    """Dynamically scans static/images/ for standard image formats"""
    if not os.path.exists(IMAGES_FOLDER):
        return []
    valid_extensions = ('.png', '.jpg', '.jpeg', '.gif', '.webp')
    return [f for f in os.listdir(IMAGES_FOLDER) if f.lower().endswith(valid_extensions)]


# --- HTML TEMPLATE (Embedded for a self-contained app) ---
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Jeremiah Ope | Portfolio</title>
    <!-- Google Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet">
    <!-- Bootstrap 5 CSS -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
    <!-- Google Model Viewer Component for 3D GLB Rendering -->
    <script type="module" src="https://ajax.googleapis.com/ajax/libs/model-viewer/3.4.0/model-viewer.min.js"></script>
    <style>
        :root {
            --bg-primary: #0a0a0f;
            --bg-secondary: #12121a;
            --bg-card: #16161f;
            --bg-card-hover: #1c1c28;
            --border-subtle: rgba(255,255,255,0.06);
            --border-hover: rgba(255,255,255,0.12);
            --text-primary: #f0f0f5;
            --text-secondary: #8a8a9a;
            --text-muted: #5a5a6a;
            --accent: #7c6fff;
            --accent-glow: rgba(124,111,255,0.3);
            --accent-secondary: #00d4aa;
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        html {
            scroll-behavior: smooth;
        }

        body {
            background-color: var(--bg-primary);
            color: var(--text-primary);
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            line-height: 1.6;
            overflow-x: hidden;
        }

        h1, h2, h3, h4, h5, h6 {
            font-family: 'Space Grotesk', sans-serif;
            font-weight: 600;
            letter-spacing: -0.02em;
        }

        /* ===== NAVBAR ===== */
        .navbar {
            background: rgba(10, 10, 15, 0.8) !important;
            backdrop-filter: blur(20px) saturate(180%);
            -webkit-backdrop-filter: blur(20px) saturate(180%);
            border-bottom: 1px solid var(--border-subtle);
            padding: 1rem 0;
            transition: all 0.3s ease;
        }

        .navbar.scrolled {
            background: rgba(10, 10, 15, 0.95) !important;
            padding: 0.6rem 0;
            box-shadow: 0 4px 30px rgba(0,0,0,0.3);
        }

        .navbar-brand {
            font-family: 'Space Grotesk', sans-serif;
            font-weight: 700;
            font-size: 1.3rem;
            letter-spacing: 0.05em;
            color: var(--text-primary) !important;
            position: relative;
        }

        .navbar-brand::after {
            content: '';
            position: absolute;
            bottom: -2px;
            left: 0;
            width: 0;
            height: 2px;
            background: var(--accent);
            transition: width 0.3s ease;
        }

        .navbar-brand:hover::after {
            width: 100%;
        }

        .nav-link {
            font-family: 'Space Grotesk', sans-serif;
            font-weight: 500;
            font-size: 0.9rem;
            letter-spacing: 0.02em;
            color: var(--text-secondary) !important;
            padding: 0.5rem 1rem !important;
            position: relative;
            transition: color 0.3s ease;
        }

        .nav-link::after {
            content: '';
            position: absolute;
            bottom: 0;
            left: 50%;
            width: 0;
            height: 2px;
            background: var(--accent);
            transition: all 0.3s ease;
            transform: translateX(-50%);
        }

        .nav-link:hover {
            color: var(--text-primary) !important;
        }

        .nav-link:hover::after {
            width: 60%;
        }

        /* ===== HERO ===== */
        .hero-section {
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            position: relative;
            overflow: hidden;
            padding: 120px 0 80px;
        }

        .hero-bg {
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background:
                radial-gradient(ellipse 80% 50% at 50% -20%, rgba(124,111,255,0.15), transparent),
                radial-gradient(ellipse 60% 40% at 80% 80%, rgba(0,212,170,0.08), transparent);
            pointer-events: none;
        }

        .hero-grid {
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background-image:
                linear-gradient(rgba(255,255,255,0.02) 1px, transparent 1px),
                linear-gradient(90deg, rgba(255,255,255,0.02) 1px, transparent 1px);
            background-size: 60px 60px;
            mask-image: radial-gradient(ellipse 60% 60% at 50% 50%, black, transparent);
            -webkit-mask-image: radial-gradient(ellipse 60% 60% at 50% 50%, black, transparent);
            pointer-events: none;
        }

        .hero-content {
            position: relative;
            z-index: 2;
        }

        .hero-badge {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            padding: 8px 20px;
            background: rgba(124,111,255,0.1);
            border: 1px solid rgba(124,111,255,0.2);
            border-radius: 100px;
            font-family: 'Space Grotesk', sans-serif;
            font-size: 0.85rem;
            font-weight: 500;
            color: var(--accent);
            margin-bottom: 2rem;
            animation: fadeInUp 0.8s ease forwards;
            opacity: 0;
        }

        .hero-badge .dot {
            width: 8px;
            height: 8px;
            background: var(--accent);
            border-radius: 50%;
            animation: pulse 2s ease-in-out infinite;
        }

        @keyframes pulse {
            0%, 100% { opacity: 1; transform: scale(1); }
            50% { opacity: 0.5; transform: scale(0.8); }
        }

        .hero-title {
            font-size: clamp(3rem, 8vw, 6rem);
            font-weight: 700;
            line-height: 1.05;
            margin-bottom: 1.5rem;
            background: linear-gradient(135deg, #fff 0%, #a5a5b5 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            animation: fadeInUp 0.8s ease 0.2s forwards;
            opacity: 0;
        }

        .hero-subtitle {
            font-size: 1.25rem;
            color: var(--text-secondary);
            max-width: 560px;
            margin: 0 auto 2.5rem;
            font-weight: 300;
            line-height: 1.7;
            animation: fadeInUp 0.8s ease 0.4s forwards;
            opacity: 0;
        }

        .hero-cta {
            display: inline-flex;
            align-items: center;
            gap: 12px;
            padding: 14px 36px;
            background: var(--accent);
            color: #fff;
            font-family: 'Space Grotesk', sans-serif;
            font-weight: 600;
            font-size: 0.95rem;
            letter-spacing: 0.02em;
            border: none;
            border-radius: 100px;
            text-decoration: none;
            transition: all 0.3s ease;
            box-shadow: 0 4px 20px var(--accent-glow);
            animation: fadeInUp 0.8s ease 0.6s forwards;
            opacity: 0;
        }

        .hero-cta:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 30px var(--accent-glow);
            color: #fff;
        }

        .hero-cta svg {
            transition: transform 0.3s ease;
        }

        .hero-cta:hover svg {
            transform: translateY(3px);
        }

        .scroll-indicator {
            position: absolute;
            bottom: 40px;
            left: 50%;
            transform: translateX(-50%);
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 8px;
            color: var(--text-muted);
            font-size: 0.75rem;
            font-family: 'Space Grotesk', sans-serif;
            letter-spacing: 0.1em;
            text-transform: uppercase;
            animation: fadeInUp 0.8s ease 1s forwards;
            opacity: 0;
        }

        .scroll-indicator .mouse {
            width: 22px;
            height: 36px;
            border: 2px solid var(--text-muted);
            border-radius: 12px;
            position: relative;
        }

        .scroll-indicator .mouse::after {
            content: '';
            position: absolute;
            top: 6px;
            left: 50%;
            transform: translateX(-50%);
            width: 4px;
            height: 6px;
            background: var(--text-muted);
            border-radius: 2px;
            animation: scrollWheel 2s ease-in-out infinite;
        }

        @keyframes scrollWheel {
            0%, 100% { opacity: 1; top: 6px; }
            50% { opacity: 0.3; top: 16px; }
        }

        @keyframes fadeInUp {
            from { opacity: 0; transform: translateY(30px); }
            to { opacity: 1; transform: translateY(0); }
        }

        /* ===== SECTIONS ===== */
        section {
            position: relative;
        }

        .section-header {
            margin-bottom: 3rem;
        }

        .section-label {
            display: inline-block;
            font-family: 'Space Grotesk', sans-serif;
            font-size: 0.75rem;
            font-weight: 600;
            letter-spacing: 0.15em;
            text-transform: uppercase;
            color: var(--accent);
            margin-bottom: 0.75rem;
        }

        .section-title {
            font-size: clamp(1.8rem, 4vw, 2.5rem);
            font-weight: 700;
            color: var(--text-primary);
            margin-bottom: 0.75rem;
        }

        .section-desc {
            color: var(--text-secondary);
            font-size: 1.05rem;
            max-width: 500px;
        }

        /* ===== CARDS ===== */
        .card {
            background: var(--bg-card);
            border: 1px solid var(--border-subtle);
            border-radius: 16px;
            overflow: hidden;
            transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
            height: 100%;
        }

        .card:hover {
            transform: translateY(-6px);
            border-color: var(--border-hover);
            box-shadow: 0 20px 40px rgba(0,0,0,0.4), 0 0 0 1px rgba(124,111,255,0.1);
        }

        .card-body {
            padding: 1.5rem;
        }

        .card-title {
            color: var(--text-primary);
            font-family: 'Space Grotesk', sans-serif;
            font-weight: 600;
            font-size: 1.1rem;
            margin-bottom: 0.5rem;
        }

        .card-text {
            color: var(--text-secondary);
            font-size: 0.9rem;
            line-height: 1.6;
        }

        /* ===== 3D MODELS ===== */
        model-viewer {
            width: 100%;
            height: 320px;
            background: linear-gradient(135deg, #1a1a25 0%, #12121a 100%);
            border-bottom: 1px solid var(--border-subtle);
        }

        .model-card .card-body {
            position: relative;
        }

        .model-card .card-body::before {
            content: '';
            position: absolute;
            top: -1px;
            left: 20%;
            right: 20%;
            height: 1px;
            background: linear-gradient(90deg, transparent, var(--accent), transparent);
            opacity: 0;
            transition: opacity 0.4s ease;
        }

        .model-card:hover .card-body::before {
            opacity: 0.5;
        }

        .model-badge {
            display: inline-block;
            padding: 4px 12px;
            background: rgba(124,111,255,0.1);
            border: 1px solid rgba(124,111,255,0.2);
            border-radius: 6px;
            font-size: 0.7rem;
            font-weight: 600;
            color: var(--accent);
            letter-spacing: 0.05em;
            text-transform: uppercase;
            margin-bottom: 0.75rem;
        }

        /* ===== REELS ===== */
        .reel-card .ratio {
            border-radius: 16px 16px 0 0;
            overflow: hidden;
            background: var(--bg-secondary);
        }

        .reel-card iframe {
            border: none;
        }

        .reel-card .card-body {
            padding-top: 1.25rem;
        }

        /* ===== GALLERY ===== */
        .gallery-card {
            position: relative;
            border-radius: 16px;
            overflow: hidden;
            cursor: pointer;
            aspect-ratio: 4/3;
        }

        .gallery-card img {
            width: 100%;
            height: 100%;
            object-fit: cover;
            transition: transform 0.6s cubic-bezier(0.4, 0, 0.2, 1);
        }

        .gallery-card:hover img {
            transform: scale(1.08);
        }

        .gallery-card .overlay {
            position: absolute;
            inset: 0;
            background: linear-gradient(to top, rgba(10,10,15,0.9) 0%, transparent 60%);
            opacity: 0;
            transition: opacity 0.4s ease;
            display: flex;
            align-items: flex-end;
            padding: 1.25rem;
        }

        .gallery-card:hover .overlay {
            opacity: 1;
        }

        .gallery-card .overlay-text {
            font-family: 'Space Grotesk', sans-serif;
            font-weight: 500;
            font-size: 0.9rem;
            color: var(--text-primary);
            transform: translateY(10px);
            transition: transform 0.4s ease;
        }

        .gallery-card:hover .overlay-text {
            transform: translateY(0);
        }

        /* ===== ALERTS ===== */
        .alert-dark {
            background: var(--bg-card);
            border: 1px dashed var(--border-hover);
            color: var(--text-secondary);
            border-radius: 16px;
            padding: 2.5rem;
        }

        .alert-dark code {
            color: var(--accent);
            background: rgba(124,111,255,0.1);
            padding: 2px 8px;
            border-radius: 4px;
            font-size: 0.85em;
        }

        /* ===== MODAL ===== */
        .modal-content {
            background: var(--bg-secondary);
            border: 1px solid var(--border-subtle);
            border-radius: 20px;
            overflow: hidden;
        }

        .modal-body {
            padding: 0;
        }

        .modal-body img {
            width: 100%;
            max-height: 80vh;
            object-fit: contain;
        }

        .btn-close-white {
            filter: drop-shadow(0 2px 4px rgba(0,0,0,0.5));
            z-index: 10;
            opacity: 0.8;
            transition: opacity 0.2s;
        }

        .btn-close-white:hover {
            opacity: 1;
        }

        /* ===== FOOTER ===== */
        footer {
            background: var(--bg-secondary);
            border-top: 1px solid var(--border-subtle);
            padding: 50px 0 40px;
            margin-top: 100px;
        }

        .footer-brand {
            font-family: 'Space Grotesk', sans-serif;
            font-weight: 700;
            font-size: 1.1rem;
            color: var(--text-primary);
            letter-spacing: 0.05em;
        }

        .footer-links {
            display: flex;
            gap: 2rem;
            justify-content: center;
            margin: 1.5rem 0;
        }

        .footer-links a {
            color: var(--text-secondary);
            text-decoration: none;
            font-size: 0.9rem;
            font-weight: 500;
            transition: color 0.3s ease;
            position: relative;
        }

        .footer-links a::after {
            content: '';
            position: absolute;
            bottom: -4px;
            left: 0;
            width: 0;
            height: 1px;
            background: var(--accent);
            transition: width 0.3s ease;
        }

        .footer-links a:hover {
            color: var(--text-primary);
        }

        .footer-links a:hover::after {
            width: 100%;
        }

        .footer-copy {
            color: var(--text-muted);
            font-size: 0.85rem;
        }

        /* ===== SCROLL REVEAL ===== */
        .reveal {
            opacity: 0;
            transform: translateY(40px);
            transition: all 0.8s cubic-bezier(0.4, 0, 0.2, 1);
        }

        .reveal.active {
            opacity: 1;
            transform: translateY(0);
        }

        /* ===== RESPONSIVE ===== */
        @media (max-width: 768px) {
            .hero-section {
                padding: 100px 0 60px;
            }
            .hero-title {
                font-size: 2.8rem;
            }
            .footer-links {
                flex-direction: column;
                gap: 1rem;
            }
        }
    </style>
</head>
<body>

    <!-- Navigation -->
    <nav class="navbar navbar-expand-lg navbar-dark fixed-top">
        <div class="container">
            <a class="navbar-brand" href="#">JEREMIAH OPE</a>
            <button class="navbar-toggler border-0" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav">
                <span class="navbar-toggler-icon"></span>
            </button>
            <div class="collapse navbar-collapse" id="navbarNav">
                <ul class="navbar-nav ms-auto">
                    <li class="nav-item"><a class="nav-link" href="#models">3D Models</a></li>
                    <li class="nav-item"><a class="nav-link" href="#reels">Reels</a></li>
                    <li class="nav-item"><a class="nav-link" href="#images">Gallery</a></li>
                </ul>
            </div>
        </div>
    </nav>

    <!-- Hero Section -->
    <header class="hero-section text-center">
        <div class="hero-bg"></div>
        <div class="hero-grid"></div>
        <div class="container hero-content">
            <div class="hero-badge">
                <span class="dot"></span>
                Creative Developer & 3D Artist
            </div>
            <h1 class="hero-title">Jeremiah Ope</h1>
            <p class="hero-subtitle">
                Crafting immersive digital experiences through interactive 3D models, cinematic video showcases, and stunning visual renders.
            </p>
            <a href="#models" class="hero-cta">
                Explore Portfolio
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M12 5v14M5 12l7 7 7-7"/>
                </svg>
            </a>
        </div>
        <div class="scroll-indicator">
            <div class="mouse"></div>
            <span>Scroll</span>
        </div>
    </header>

    <div class="container my-5">

        <!-- 3D Models Section -->
        <section id="models" class="mb-5 py-5 reveal">
            <div class="section-header">
                <span class="section-label">Interactive</span>
                <h2 class="section-title">3D Models(blender)</h2>
                <p class="section-desc">Drag, zoom, and explore these real-time rendered 3D assets directly in your browser.</p>
            </div>
            {% if models %}
            <div class="row g-4">
                {% for model in models %}
                <div class="col-md-6 col-lg-4">
                    <div class="card model-card h-100">
                        <model-viewer
                            src="{{ url_for('static', filename='models/' + model) }}"
                            alt="3D model: {{ model }}"
                            auto-rotate
                            camera-controls
                            shadow-intensity="1"
                            exposure="1.2"
                            environment-image="neutral">
                        </model-viewer>
                        <div class="card-body">
                            <span class="model-badge">GLB Model</span>
                            <h5 class="card-title text-capitalize">{{ model.replace('.glb', '').replace('_', ' ').replace('-', ' ') }}</h5>
                            <p class="card-text">Interact with the model directly in your browser. Pinch to zoom, drag to rotate, and scroll to pan.</p>
                        </div>
                    </div>
                </div>
                {% endfor %}
            </div>
            {% else %}
            <div class="alert alert-dark text-center" role="alert">
                <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" class="mb-3" style="color: var(--text-muted);">
                    <path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/>
                    <polyline points="3.27 6.96 12 12.01 20.73 6.96"/>
                    <line x1="12" y1="22.08" x2="12" y2="12"/>
                </svg>
                <p class="mb-0">No .glb models found in <code>static/models/</code>.<br>Drop some 3D files there to display them!</p>
            </div>
            {% endif %}
        </section>

        <!-- Reels Section -->
        <section id="reels" class="mb-5 py-5 reveal">
            <div class="section-header">
                <span class="section-label">Showcase</span>
                <h2 class="section-title">Video Reels</h2>
                <p class="section-desc">A curated selection of motion work, animations, and cinematic projects.</p>
            </div>
            {% if reels %}
            <div class="row g-4">
                {% for reel in reels %}
                <div class="col-md-6">
                    <div class="card reel-card h-100">
                        <div class="ratio ratio-16x9">
                            <iframe src="{{ reel.url }}" title="{{ reel.title }}" allowfullscreen loading="lazy"></iframe>
                        </div>
                        <div class="card-body">
                            <h5 class="card-title">{{ reel.title }}</h5>
                            <p class="card-text">{{ reel.description }}</p>
                        </div>
                    </div>
                </div>
                {% endfor %}
            </div>
            {% else %}
            <div class="alert alert-dark text-center" role="alert">
                <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" class="mb-3" style="color: var(--text-muted);">
                    <rect x="2" y="2" width="20" height="20" rx="2.18" ry="2.18"/>
                    <line x1="7" y1="2" x2="7" y2="22"/>
                    <line x1="17" y1="2" x2="17" y2="22"/>
                    <line x1="2" y1="12" x2="22" y2="12"/>
                    <line x1="2" y1="7" x2="7" y2="7"/>
                    <line x1="2" y1="17" x2="7" y2="17"/>
                    <line x1="17" y1="17" x2="22" y2="17"/>
                    <line x1="17" y1="7" x2="22" y2="7"/>
                </svg>
                <p class="mb-0">No YouTube reels configured.<br>Update the <code>REELS</code> list in <code>app.py</code>.</p>
            </div>
            {% endif %}
        </section>

        <!-- Images Section -->
        <section id="images" class="mb-5 py-5 reveal">
            <div class="section-header">
                <span class="section-label">Gallery</span>
                <h2 class="section-title">2D Renders</h2>
                <p class="section-desc">Still images, concept art, and rendered frames from various creative projects.</p>
            </div>
            {% if images %}
            <div class="row g-3">
                {% for img in images %}
                <div class="col-sm-6 col-md-4 col-lg-3">
                    <div class="gallery-card" data-bs-toggle="modal" data-bs-target="#imageModal" onclick="setModalImage(this.querySelector('img').src)">
                        <img src="{{ url_for('static', filename='images/' + img) }}" alt="{{ img }}">
                        <div class="overlay">
                            <span class="overlay-text">{{ img.split('.')[0].replace('_', ' ').replace('-', ' ').title() }}</span>
                        </div>
                    </div>
                </div>
                {% endfor %}
            </div>
            {% else %}
            <div class="alert alert-dark text-center" role="alert">
                <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" class="mb-3" style="color: var(--text-muted);">
                    <rect x="3" y="3" width="18" height="18" rx="2" ry="2"/>
                    <circle cx="8.5" cy="8.5" r="1.5"/>
                    <polyline points="21 15 16 10 5 21"/>
                </svg>
                <p class="mb-0">No images found in <code>static/images/</code>.<br>Drop some image files there to display them!</p>
            </div>
            {% endif %}
        </section>

    </div>

    <!-- Image Lightbox Modal -->
    <div class="modal fade" id="imageModal" tabindex="-1" aria-hidden="true">
        <div class="modal-dialog modal-dialog-centered modal-xl">
            <div class="modal-content">
                <div class="modal-body text-center position-relative">
                    <button type="button" class="btn-close btn-close-white position-absolute top-0 end-0 m-4" data-bs-dismiss="modal" aria-label="Close"></button>
                    <img id="modalImg" src="" class="img-fluid" alt="Enlarged view">
                </div>
            </div>
        </div>
    </div>

    <!-- Footer -->
    <footer class="text-center">
        <div class="container">
            <div class="footer-brand">JEREMIAH OPE</div>
            <div class="footer-links">
                <a href="#models">3D Models</a>
                <a href="#reels">Reels</a>
                <a href="#images">Gallery</a>
            </div>
            <p class="footer-copy">&copy; 2026 Jeremiah Ope. All Rights Reserved.</p>
        </div>
    </footer>

    <!-- Bootstrap Bundle with Popper JS -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
    <script>
        // Update modal image
        function setModalImage(src) {
            document.getElementById('modalImg').src = src;
        }

        // Navbar scroll effect
        const navbar = document.querySelector('.navbar');
        window.addEventListener('scroll', () => {
            if (window.scrollY > 50) {
                navbar.classList.add('scrolled');
            } else {
                navbar.classList.remove('scrolled');
            }
        });

        // Scroll reveal animation
        const revealElements = document.querySelectorAll('.reveal');
        const revealObserver = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('active');
                }
            });
        }, { threshold: 0.1, rootMargin: '0px 0px -50px 0px' });

        revealElements.forEach(el => revealObserver.observe(el));
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    models = get_3d_models()
    images = get_images()
    return render_template_string(HTML_TEMPLATE, models=models, reels=REELS, images=images)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
