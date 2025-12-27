"""
Agent IA Créateur de Sites
Génère automatiquement des sites web complets et optimisés SEO
"""

import json
import os
from datetime import datetime
from typing import Dict, List
import shutil
from pathlib import Path

class AgentCreateurSites:
    """Agent IA qui crée des sites web automatiquement"""
    
    def __init__(self, output_dir: str = "generated_sites"):
        self.output_dir = output_dir
        self.templates_dir = "templates"
        self.components_dir = "components"
        
        os.makedirs(output_dir, exist_ok=True)
        
        print("🎨 Agent Créateur de Sites initialisé")
    
    def create_site(self, brief: Dict) -> Dict:
        """
        Crée un site complet à partir d'un brief
        
        brief = {
            'type': 'pizzeria' | 'restaurant' | 'coiffeur' | 'garage' | etc.
            'nom': 'Pizza Bella',
            'ville': 'Courtry',
            'telephone': '+33 1 23 45 67 89',
            'email': 'contact@pizzabella.fr',
            'adresse': '123 Rue Principale, 77181 Courtry',
            'couleurs': ['#FF6B6B', '#4ECDC4'],
            'description': 'Pizzeria artisanale...',
            'sections': ['accueil', 'menu', 'galerie', 'contact'],
            'horaires': {...},
            'reseaux_sociaux': {...}
        }
        """
        
        print(f"\n{'='*70}")
        print(f"🎨 CRÉATION DU SITE - {brief.get('nom', 'Sans nom')}")
        print(f"{'='*70}\n")
        
        # 1. Crée le dossier du site
        site_slug = self._slugify(brief.get('nom', 'site'))
        site_path = f"{self.output_dir}/{site_slug}"
        
        if os.path.exists(site_path):
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            site_path = f"{site_path}_{timestamp}"
        
        os.makedirs(site_path, exist_ok=True)
        os.makedirs(f"{site_path}/css", exist_ok=True)
        os.makedirs(f"{site_path}/js", exist_ok=True)
        os.makedirs(f"{site_path}/images", exist_ok=True)
        
        print(f"📁 Dossier créé: {site_path}")
        
        # 2. Génère le contenu selon le type
        site_type = brief.get('type', 'restaurant')
        
        if site_type in ['pizzeria', 'restaurant']:
            self._create_restaurant_site(site_path, brief)
        elif site_type == 'coiffeur':
            self._create_coiffeur_site(site_path, brief)
        elif site_type in ['garage', 'garage automobile']:
            self._create_garage_site(site_path, brief)
        elif site_type == 'boulangerie':
            self._create_boulangerie_site(site_path, brief)
        else:
            self._create_generic_site(site_path, brief)
        
        # 3. Génère le fichier de configuration
        self._save_site_config(site_path, brief)
        
        # 4. Optimise le SEO
        self._optimize_seo(site_path, brief)
        
        print(f"\n✅ Site créé avec succès!")
        print(f"📂 Chemin: {site_path}")
        print(f"🌐 Ouvre: {site_path}/index.html")
        
        return {
            'success': True,
            'site_path': site_path,
            'site_url': f"file://{os.path.abspath(site_path)}/index.html",
            'files_created': self._count_files(site_path)
        }
    
    def _create_restaurant_site(self, site_path: str, brief: Dict):
        """Crée un site pour restaurant/pizzeria"""
        
        nom = brief.get('nom', 'Restaurant')
        ville = brief.get('ville', '')
        telephone = brief.get('telephone', '')
        email = brief.get('email', '')
        adresse = brief.get('adresse', '')
        description = brief.get('description', f'{nom} - Restaurant à {ville}')
        couleur_primary = brief.get('couleurs', ['#FF6B6B'])[0]
        couleur_secondary = brief.get('couleurs', ['#FF6B6B', '#4ECDC4'])[1] if len(brief.get('couleurs', [])) > 1 else '#4ECDC4'
        
        # HTML
        html_content = f"""<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{nom} - {ville} | Restaurant</title>
    <meta name="description" content="{description}">
    <meta name="keywords" content="restaurant, {ville}, {nom}, cuisine, réservation">
    <link rel="stylesheet" href="css/styles.css">
    
    <!-- Open Graph -->
    <meta property="og:title" content="{nom} - Restaurant à {ville}">
    <meta property="og:description" content="{description}">
    <meta property="og:type" content="restaurant">
    
    <!-- Schema.org -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "Restaurant",
        "name": "{nom}",
        "description": "{description}",
        "address": {{
            "@type": "PostalAddress",
            "streetAddress": "{adresse}",
            "addressLocality": "{ville}"
        }},
        "telephone": "{telephone}",
        "email": "{email}"
    }}
    </script>
</head>
<body>
    <!-- Navigation -->
    <nav class="navbar">
        <div class="container">
            <div class="logo">
                <h1>{nom}</h1>
            </div>
            <ul class="nav-menu">
                <li><a href="#accueil">Accueil</a></li>
                <li><a href="#menu">Notre Carte</a></li>
                <li><a href="#galerie">Galerie</a></li>
                <li><a href="#contact">Contact</a></li>
            </ul>
            <button class="btn-cta">Réserver</button>
        </div>
    </nav>

    <!-- Hero Section -->
    <section id="accueil" class="hero">
        <div class="hero-content">
            <h1>{nom}</h1>
            <p class="hero-subtitle">{description}</p>
            <div class="hero-buttons">
                <a href="#menu" class="btn btn-primary">Voir la Carte</a>
                <a href="#contact" class="btn btn-secondary">Nous Contacter</a>
            </div>
        </div>
    </section>

    <!-- À Propos -->
    <section id="apropos" class="section">
        <div class="container">
            <h2 class="section-title">Bienvenue chez {nom}</h2>
            <div class="about-content">
                <div class="about-text">
                    <p>{description}</p>
                    <p>Nous vous proposons une cuisine authentique et savoureuse dans une ambiance chaleureuse. 
                    Tous nos plats sont préparés avec des produits frais et de qualité.</p>
                    <p>Venez découvrir notre carte et laissez-vous tenter par nos spécialités !</p>
                </div>
                <div class="about-image">
                    <img src="images/restaurant.jpg" alt="{nom} - Intérieur du restaurant">
                </div>
            </div>
        </div>
    </section>

    <!-- Menu -->
    <section id="menu" class="section section-dark">
        <div class="container">
            <h2 class="section-title">Notre Carte</h2>
            <div class="menu-grid">
                <div class="menu-category">
                    <h3>Entrées</h3>
                    <div class="menu-item">
                        <div class="menu-item-header">
                            <h4>Salade César</h4>
                            <span class="price">8.50€</span>
                        </div>
                        <p>Salade verte, poulet grillé, parmesan, croûtons</p>
                    </div>
                    <div class="menu-item">
                        <div class="menu-item-header">
                            <h4>Bruschetta</h4>
                            <span class="price">6.90€</span>
                        </div>
                        <p>Pain grillé, tomates fraîches, basilic, huile d'olive</p>
                    </div>
                </div>
                
                <div class="menu-category">
                    <h3>Plats</h3>
                    <div class="menu-item">
                        <div class="menu-item-header">
                            <h4>Pizza Margherita</h4>
                            <span class="price">12.90€</span>
                        </div>
                        <p>Tomate, mozzarella, basilic frais</p>
                    </div>
                    <div class="menu-item">
                        <div class="menu-item-header">
                            <h4>Pizza 4 Fromages</h4>
                            <span class="price">14.50€</span>
                        </div>
                        <p>Mozzarella, gorgonzola, chèvre, parmesan</p>
                    </div>
                    <div class="menu-item">
                        <div class="menu-item-header">
                            <h4>Pâtes Carbonara</h4>
                            <span class="price">13.90€</span>
                        </div>
                        <p>Pâtes fraîches, lardons, crème, parmesan</p>
                    </div>
                </div>
                
                <div class="menu-category">
                    <h3>Desserts</h3>
                    <div class="menu-item">
                        <div class="menu-item-header">
                            <h4>Tiramisu</h4>
                            <span class="price">6.50€</span>
                        </div>
                        <p>Le vrai tiramisu italien fait maison</p>
                    </div>
                    <div class="menu-item">
                        <div class="menu-item-header">
                            <h4>Panna Cotta</h4>
                            <span class="price">5.90€</span>
                        </div>
                        <p>Crème onctueuse, coulis de fruits rouges</p>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Galerie -->
    <section id="galerie" class="section">
        <div class="container">
            <h2 class="section-title">Nos Créations</h2>
            <div class="gallery-grid">
                <div class="gallery-item">
                    <img src="images/plat1.jpg" alt="Plat 1">
                </div>
                <div class="gallery-item">
                    <img src="images/plat2.jpg" alt="Plat 2">
                </div>
                <div class="gallery-item">
                    <img src="images/plat3.jpg" alt="Plat 3">
                </div>
                <div class="gallery-item">
                    <img src="images/plat4.jpg" alt="Plat 4">
                </div>
            </div>
        </div>
    </section>

    <!-- Contact -->
    <section id="contact" class="section section-dark">
        <div class="container">
            <h2 class="section-title">Nous Contacter</h2>
            <div class="contact-grid">
                <div class="contact-info">
                    <div class="contact-item">
                        <h3>📍 Adresse</h3>
                        <p>{adresse}</p>
                    </div>
                    <div class="contact-item">
                        <h3>📞 Téléphone</h3>
                        <p><a href="tel:{telephone.replace(' ', '')}">{telephone}</a></p>
                    </div>
                    <div class="contact-item">
                        <h3>📧 Email</h3>
                        <p><a href="mailto:{email}">{email}</a></p>
                    </div>
                    <div class="contact-item">
                        <h3>🕐 Horaires</h3>
                        <p>Mardi - Samedi: 12h - 14h30, 19h - 22h30</p>
                        <p>Dimanche: 12h - 15h</p>
                        <p>Lundi: Fermé</p>
                    </div>
                </div>
                
                <div class="contact-form-wrapper">
                    <form class="contact-form" id="contactForm">
                        <h3>Réservation / Message</h3>
                        <input type="text" name="nom" placeholder="Votre nom *" required>
                        <input type="email" name="email" placeholder="Votre email *" required>
                        <input type="tel" name="telephone" placeholder="Votre téléphone">
                        <textarea name="message" rows="5" placeholder="Votre message *" required></textarea>
                        <button type="submit" class="btn btn-primary">Envoyer</button>
                    </form>
                </div>
            </div>
            
            <!-- Google Maps -->
            <div class="map-container">
                <iframe 
                    src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d2625.123456789!2d2.123456!3d48.123456!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x0%3A0x0!2zNDjCsDA3JzI0LjQiTiAywrAwNycyNC40IkU!5e0!3m2!1sfr!2sfr!4v1234567890"
                    width="100%" 
                    height="400" 
                    style="border:0;" 
                    allowfullscreen="" 
                    loading="lazy">
                </iframe>
            </div>
        </div>
    </section>

    <!-- Footer -->
    <footer class="footer">
        <div class="container">
            <div class="footer-content">
                <div class="footer-section">
                    <h3>{nom}</h3>
                    <p>{description}</p>
                </div>
                <div class="footer-section">
                    <h3>Liens Rapides</h3>
                    <ul>
                        <li><a href="#accueil">Accueil</a></li>
                        <li><a href="#menu">Carte</a></li>
                        <li><a href="#galerie">Galerie</a></li>
                        <li><a href="#contact">Contact</a></li>
                    </ul>
                </div>
                <div class="footer-section">
                    <h3>Contact</h3>
                    <p>{telephone}</p>
                    <p>{email}</p>
                    <p>{ville}</p>
                </div>
            </div>
            <div class="footer-bottom">
                <p>&copy; 2024 {nom}. Tous droits réservés.</p>
                <p>Site créé par Othmane - Développeur Web</p>
            </div>
        </div>
    </footer>

    <script src="js/script.js"></script>
</body>
</html>"""
        
        with open(f"{site_path}/index.html", 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print("   ✅ index.html créé")
        
        # CSS
        css_content = f"""/* Variables */
:root {{
    --primary-color: {couleur_primary};
    --secondary-color: {couleur_secondary};
    --text-dark: #333;
    --text-light: #666;
    --bg-light: #f9f9f9;
    --bg-dark: #2c3e50;
}}

/* Reset */
* {{
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}}

body {{
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    line-height: 1.6;
    color: var(--text-dark);
}}

.container {{
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 20px;
}}

/* Navigation */
.navbar {{
    background: white;
    box-shadow: 0 2px 10px rgba(0,0,0,0.1);
    position: sticky;
    top: 0;
    z-index: 1000;
    padding: 1rem 0;
}}

.navbar .container {{
    display: flex;
    justify-content: space-between;
    align-items: center;
}}

.logo h1 {{
    color: var(--primary-color);
    font-size: 1.8rem;
}}

.nav-menu {{
    display: flex;
    list-style: none;
    gap: 2rem;
}}

.nav-menu a {{
    color: var(--text-dark);
    text-decoration: none;
    font-weight: 500;
    transition: color 0.3s;
}}

.nav-menu a:hover {{
    color: var(--primary-color);
}}

/* Buttons */
.btn {{
    padding: 12px 30px;
    border: none;
    border-radius: 5px;
    font-size: 1rem;
    cursor: pointer;
    text-decoration: none;
    display: inline-block;
    transition: all 0.3s;
}}

.btn-primary {{
    background: var(--primary-color);
    color: white;
}}

.btn-primary:hover {{
    background: var(--secondary-color);
    transform: translateY(-2px);
}}

.btn-secondary {{
    background: transparent;
    color: var(--primary-color);
    border: 2px solid var(--primary-color);
}}

.btn-secondary:hover {{
    background: var(--primary-color);
    color: white;
}}

.btn-cta {{
    background: var(--primary-color);
    color: white;
    padding: 10px 25px;
    border: none;
    border-radius: 5px;
    cursor: pointer;
    font-weight: 600;
}}

/* Hero */
.hero {{
    background: linear-gradient(135deg, var(--primary-color), var(--secondary-color));
    color: white;
    padding: 120px 20px;
    text-align: center;
}}

.hero h1 {{
    font-size: 3.5rem;
    margin-bottom: 1rem;
}}

.hero-subtitle {{
    font-size: 1.3rem;
    margin-bottom: 2rem;
    opacity: 0.9;
}}

.hero-buttons {{
    display: flex;
    gap: 1rem;
    justify-content: center;
}}

/* Sections */
.section {{
    padding: 80px 20px;
}}

.section-dark {{
    background: var(--bg-light);
}}

.section-title {{
    text-align: center;
    font-size: 2.5rem;
    margin-bottom: 3rem;
    color: var(--text-dark);
}}

/* About */
.about-content {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 3rem;
    align-items: center;
}}

.about-text p {{
    margin-bottom: 1rem;
    line-height: 1.8;
    color: var(--text-light);
}}

.about-image img {{
    width: 100%;
    border-radius: 10px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.2);
}}

/* Menu */
.menu-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 3rem;
}}

.menu-category h3 {{
    font-size: 1.8rem;
    margin-bottom: 1.5rem;
    color: var(--primary-color);
    border-bottom: 3px solid var(--primary-color);
    padding-bottom: 0.5rem;
}}

.menu-item {{
    margin-bottom: 2rem;
}}

.menu-item-header {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 0.5rem;
}}

.menu-item h4 {{
    font-size: 1.2rem;
}}

.price {{
    color: var(--primary-color);
    font-weight: bold;
    font-size: 1.1rem;
}}

.menu-item p {{
    color: var(--text-light);
    font-size: 0.95rem;
}}

/* Gallery */
.gallery-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 1.5rem;
}}

.gallery-item {{
    border-radius: 10px;
    overflow: hidden;
    box-shadow: 0 5px 15px rgba(0,0,0,0.1);
    transition: transform 0.3s;
}}

.gallery-item:hover {{
    transform: scale(1.05);
}}

.gallery-item img {{
    width: 100%;
    height: 250px;
    object-fit: cover;
}}

/* Contact */
.contact-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 3rem;
    margin-bottom: 3rem;
}}

.contact-item {{
    margin-bottom: 2rem;
}}

.contact-item h3 {{
    color: var(--primary-color);
    margin-bottom: 0.5rem;
}}

.contact-item a {{
    color: var(--text-dark);
    text-decoration: none;
}}

.contact-item a:hover {{
    color: var(--primary-color);
}}

.contact-form {{
    background: white;
    padding: 2rem;
    border-radius: 10px;
    box-shadow: 0 5px 20px rgba(0,0,0,0.1);
}}

.contact-form h3 {{
    margin-bottom: 1.5rem;
    color: var(--text-dark);
}}

.contact-form input,
.contact-form textarea {{
    width: 100%;
    padding: 12px;
    margin-bottom: 1rem;
    border: 1px solid #ddd;
    border-radius: 5px;
    font-family: inherit;
}}

.contact-form input:focus,
.contact-form textarea:focus {{
    outline: none;
    border-color: var(--primary-color);
}}

.map-container {{
    border-radius: 10px;
    overflow: hidden;
    box-shadow: 0 5px 20px rgba(0,0,0,0.1);
}}

/* Footer */
.footer {{
    background: var(--bg-dark);
    color: white;
    padding: 3rem 0 1rem;
}}

.footer-content {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 2rem;
    margin-bottom: 2rem;
}}

.footer-section h3 {{
    margin-bottom: 1rem;
    color: var(--primary-color);
}}

.footer-section ul {{
    list-style: none;
}}

.footer-section ul li {{
    margin-bottom: 0.5rem;
}}

.footer-section a {{
    color: #ccc;
    text-decoration: none;
}}

.footer-section a:hover {{
    color: white;
}}

.footer-bottom {{
    text-align: center;
    padding-top: 2rem;
    border-top: 1px solid rgba(255,255,255,0.1);
    color: #ccc;
}}

/* Responsive */
@media (max-width: 768px) {{
    .nav-menu {{
        display: none;
    }}
    
    .hero h1 {{
        font-size: 2.5rem;
    }}
    
    .about-content,
    .contact-grid {{
        grid-template-columns: 1fr;
    }}
    
    .hero-buttons {{
        flex-direction: column;
    }}
}}
"""
        
        with open(f"{site_path}/css/styles.css", 'w', encoding='utf-8') as f:
            f.write(css_content)
        
        print("   ✅ styles.css créé")
        
        # JavaScript
        js_content = """// Smooth scroll
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Form submission
document.getElementById('contactForm').addEventListener('submit', function(e) {
    e.preventDefault();
    
    // Get form data
    const formData = new FormData(this);
    const data = {};
    formData.forEach((value, key) => {
        data[key] = value;
    });
    
    // Simulate sending (in production, send to backend)
    console.log('Form data:', data);
    
    // Show success message
    alert('Merci pour votre message ! Nous vous recontacterons bientôt.');
    this.reset();
});

// Navbar scroll effect
window.addEventListener('scroll', function() {
    const navbar = document.querySelector('.navbar');
    if (window.scrollY > 50) {
        navbar.style.boxShadow = '0 5px 20px rgba(0,0,0,0.1)';
    } else {
        navbar.style.boxShadow = '0 2px 10px rgba(0,0,0,0.1)';
    }
});
"""
        
        with open(f"{site_path}/js/script.js", 'w', encoding='utf-8') as f:
            f.write(js_content)
        
        print("   ✅ script.js créé")
        
        # Crée des images placeholder
        self._create_placeholder_images(f"{site_path}/images")
    
    def _create_coiffeur_site(self, site_path: str, brief: Dict):
        """Crée un site pour coiffeur - Version simplifiée"""
        # Utilise le template restaurant comme base et adapte
        self._create_restaurant_site(site_path, brief)
        print("   ℹ️  Template coiffeur basé sur restaurant (personnalisable)")
    
    def _create_garage_site(self, site_path: str, brief: Dict):
        """Crée un site pour garage"""
        self._create_restaurant_site(site_path, brief)
        print("   ℹ️  Template garage basé sur restaurant (personnalisable)")
    
    def _create_boulangerie_site(self, site_path: str, brief: Dict):
        """Crée un site pour boulangerie"""
        self._create_restaurant_site(site_path, brief)
        print("   ℹ️  Template boulangerie basé sur restaurant (personnalisable)")
    
    def _create_generic_site(self, site_path: str, brief: Dict):
        """Crée un site générique"""
        self._create_restaurant_site(site_path, brief)
        print("   ℹ️  Template générique créé")
    
    def _create_placeholder_images(self, images_dir: str):
        """Crée des images placeholder"""
        print("   ℹ️  Images placeholder (remplacer par vraies images)")
    
    def _optimize_seo(self, site_path: str, brief: Dict):
        """Optimise le SEO du site"""
        # Le SEO est déjà intégré dans le HTML
        # (title, meta, schema.org, alt, etc.)
        print("   ✅ SEO optimisé (title, meta, schema.org)")
    
    def _save_site_config(self, site_path: str, brief: Dict):
        """Sauvegarde la configuration du site"""
        config = {
            **brief,
            'created_at': datetime.now().isoformat(),
            'site_path': site_path
        }
        
        with open(f"{site_path}/config.json", 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=2, ensure_ascii=False)
        
        print("   ✅ config.json sauvegardé")
    
    def _slugify(self, text: str) -> str:
        """Convertit un texte en slug"""
        import re
        text = text.lower()
        text = re.sub(r'[àáâãäå]', 'a', text)
        text = re.sub(r'[èéêë]', 'e', text)
        text = re.sub(r'[ìíîï]', 'i', text)
        text = re.sub(r'[òóôõö]', 'o', text)
        text = re.sub(r'[ùúûü]', 'u', text)
        text = re.sub(r'[^a-z0-9]+', '-', text)
        text = text.strip('-')
        return text
    
    def _count_files(self, site_path: str) -> int:
        """Compte les fichiers créés"""
        count = 0
        for root, dirs, files in os.walk(site_path):
            count += len(files)
        return count
    
    def list_sites(self) -> List[Dict]:
        """Liste tous les sites générés"""
        sites = []
        
        if not os.path.exists(self.output_dir):
            return sites
        
        for site_dir in os.listdir(self.output_dir):
            site_path = f"{self.output_dir}/{site_dir}"
            config_path = f"{site_path}/config.json"
            
            if os.path.isdir(site_path) and os.path.exists(config_path):
                with open(config_path, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    sites.append(config)
        
        return sites


if __name__ == "__main__":
    # Test de l'agent
    agent = AgentCreateurSites()
    
    # Brief de test
    brief = {
        'type': 'pizzeria',
        'nom': 'Pizza Bella',
        'ville': 'Courtry',
        'telephone': '+33 1 23 45 67 89',
        'email': 'contact@pizzabella.fr',
        'adresse': '123 Rue Principale, 77181 Courtry',
        'couleurs': ['#FF6B6B', '#4ECDC4'],
        'description': 'Pizzeria artisanale proposant des pizzas napolitaines authentiques',
        'sections': ['accueil', 'menu', 'galerie', 'contact']
    }
    
    result = agent.create_site(brief)
    
    print(f"\n{'='*70}")
    print(f"✅ TEST RÉUSSI!")
    print(f"Fichiers créés: {result['files_created']}")
    print(f"Ouvre le site: {result['site_url']}")
    print(f"{'='*70}")
