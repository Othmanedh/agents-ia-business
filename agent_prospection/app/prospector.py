"""
Agent IA de Prospection Automatique
Module principal pour la recherche de commerces ville par ville
"""

import requests
import json
import time
import re
from typing import List, Dict, Optional
from bs4 import BeautifulSoup
from urllib.parse import urlparse, urljoin
import sqlite3
from datetime import datetime

class ProspectingAgent:
    """Agent IA qui prospecte automatiquement les commerces"""
    
    def __init__(self, db_path: str = "data/prospects.db"):
        self.db_path = db_path
        self.init_database()
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        
    def init_database(self):
        """Initialise la base de données SQLite"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS prospects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                business_name TEXT NOT NULL,
                business_type TEXT,
                address TEXT,
                city TEXT,
                postal_code TEXT,
                phone TEXT,
                website TEXT,
                email TEXT,
                email_confidence TEXT,
                status TEXT DEFAULT 'nouveau',
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS email_campaigns (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                prospect_id INTEGER,
                subject TEXT,
                message TEXT,
                sent_at TIMESTAMP,
                opened BOOLEAN DEFAULT 0,
                clicked BOOLEAN DEFAULT 0,
                replied BOOLEAN DEFAULT 0,
                FOREIGN KEY (prospect_id) REFERENCES prospects(id)
            )
        """)
        
        conn.commit()
        conn.close()
        print("✅ Base de données initialisée")
    
    def search_google_maps(self, city: str, postal_code: str, business_types: List[str]) -> List[Dict]:
        """
        Recherche les commerces sur Google Maps (simulation)
        En production, utiliser l'API Google Places
        """
        print(f"\n🔍 Recherche des commerces à {city} ({postal_code})...")
        
        prospects = []
        
        # Pour la démo, on simule des résultats
        # En production, remplacer par l'API Google Places
        for biz_type in business_types:
            print(f"   → Recherche: {biz_type}")
            
            # Simulation de résultats (à remplacer par vraie API)
            mock_results = self._mock_google_results(city, postal_code, biz_type)
            prospects.extend(mock_results)
            
            time.sleep(0.5)  # Rate limiting
        
        print(f"✅ {len(prospects)} commerces trouvés")
        return prospects
    
    def _mock_google_results(self, city: str, postal_code: str, biz_type: str) -> List[Dict]:
        """Simule des résultats Google Places pour la démo"""
        # En production, utiliser l'API Google Places
        return [
            {
                'business_name': f"{biz_type.title()} de {city}",
                'business_type': biz_type,
                'address': f"123 Rue Principale, {postal_code} {city}",
                'city': city,
                'postal_code': postal_code,
                'phone': '+33 1 23 45 67 89',
                'website': None
            }
        ]
    
    def extract_website_from_search(self, business_name: str, city: str) -> Optional[str]:
        """
        Recherche le site web d'une entreprise via Google
        """
        try:
            query = f"{business_name} {city} site web"
            # En production, utiliser une vraie recherche Google ou Bing API
            # Pour la démo, on retourne None
            return None
        except Exception as e:
            return None
    
    def find_email_on_website(self, website: str) -> Optional[Dict]:
        """
        Scrape un site web pour trouver l'email
        """
        if not website:
            return None
            
        try:
            print(f"   📧 Analyse du site: {website}")
            
            # Ajoute https:// si manquant
            if not website.startswith(('http://', 'https://')):
                website = 'https://' + website
            
            response = self.session.get(website, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Recherche d'emails dans le texte
            text = soup.get_text()
            email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
            emails = re.findall(email_pattern, text)
            
            # Filtrer les emails valides (exclure images, etc.)
            valid_emails = [e for e in emails if not e.endswith(('.png', '.jpg', '.gif'))]
            
            if valid_emails:
                return {
                    'email': valid_emails[0],
                    'confidence': 'high',
                    'source': 'website_scraping'
                }
            
            # Recherche dans les liens mailto:
            mailto_links = soup.find_all('a', href=re.compile(r'^mailto:'))
            if mailto_links:
                email = mailto_links[0]['href'].replace('mailto:', '').split('?')[0]
                return {
                    'email': email,
                    'confidence': 'high',
                    'source': 'mailto_link'
                }
            
            return None
            
        except Exception as e:
            print(f"   ⚠️  Erreur scraping: {str(e)}")
            return None
    
    def generate_probable_emails(self, business_name: str, website: str = None) -> List[Dict]:
        """
        Génère des emails probables basés sur le nom du commerce
        """
        emails = []
        
        # Nettoie le nom du commerce
        clean_name = re.sub(r'[^a-z0-9]', '', business_name.lower())
        
        if website:
            domain = urlparse(website).netloc.replace('www.', '')
            
            patterns = [
                f"contact@{domain}",
                f"info@{domain}",
                f"commercial@{domain}",
                f"accueil@{domain}",
            ]
            
            for pattern in patterns:
                emails.append({
                    'email': pattern,
                    'confidence': 'medium',
                    'source': 'generated'
                })
        
        # Génère aussi des emails génériques
        generic_patterns = [
            f"contact@{clean_name}.fr",
            f"info@{clean_name}.fr",
        ]
        
        for pattern in generic_patterns:
            emails.append({
                'email': pattern,
                'confidence': 'low',
                'source': 'generated_generic'
            })
        
        return emails
    
    def save_prospect(self, prospect: Dict) -> int:
        """Sauvegarde un prospect dans la base de données"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO prospects (
                business_name, business_type, address, city, postal_code,
                phone, website, email, email_confidence, status, notes
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            prospect.get('business_name'),
            prospect.get('business_type'),
            prospect.get('address'),
            prospect.get('city'),
            prospect.get('postal_code'),
            prospect.get('phone'),
            prospect.get('website'),
            prospect.get('email'),
            prospect.get('email_confidence'),
            prospect.get('status', 'nouveau'),
            prospect.get('notes', '')
        ))
        
        prospect_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return prospect_id
    
    def prospect_city(self, city: str, postal_code: str, business_types: List[str]) -> Dict:
        """
        Prospecte une ville complète
        """
        print(f"\n{'='*60}")
        print(f"🎯 PROSPECTION DE {city.upper()} ({postal_code})")
        print(f"{'='*60}")
        
        # 1. Recherche des commerces
        prospects = self.search_google_maps(city, postal_code, business_types)
        
        results = {
            'city': city,
            'postal_code': postal_code,
            'total_found': len(prospects),
            'emails_found': 0,
            'emails_probable': 0,
            'saved': 0
        }
        
        # 2. Pour chaque commerce, recherche email
        for i, prospect in enumerate(prospects, 1):
            print(f"\n[{i}/{len(prospects)}] 🏪 {prospect['business_name']}")
            
            # Recherche du site web si pas déjà présent
            if not prospect.get('website'):
                website = self.extract_website_from_search(
                    prospect['business_name'],
                    prospect['city']
                )
                prospect['website'] = website
            
            # Recherche d'email sur le site
            email_info = None
            if prospect.get('website'):
                email_info = self.find_email_on_website(prospect['website'])
            
            # Si email trouvé
            if email_info:
                prospect['email'] = email_info['email']
                prospect['email_confidence'] = email_info['confidence']
                prospect['notes'] = f"Email source: {email_info['source']}"
                results['emails_found'] += 1
                print(f"   ✅ Email trouvé: {email_info['email']}")
            
            # Sinon, génère des emails probables
            else:
                probable_emails = self.generate_probable_emails(
                    prospect['business_name'],
                    prospect.get('website')
                )
                
                if probable_emails:
                    best_email = probable_emails[0]
                    prospect['email'] = best_email['email']
                    prospect['email_confidence'] = best_email['confidence']
                    prospect['notes'] = f"Email généré (conf: {best_email['confidence']})"
                    results['emails_probable'] += 1
                    print(f"   🔮 Email probable: {best_email['email']}")
            
            # Sauvegarde dans la DB
            prospect_id = self.save_prospect(prospect)
            results['saved'] += 1
            
            time.sleep(0.5)  # Rate limiting
        
        # Résumé
        print(f"\n{'='*60}")
        print(f"📊 RÉSUMÉ DE LA PROSPECTION")
        print(f"{'='*60}")
        print(f"🏪 Commerces trouvés: {results['total_found']}")
        print(f"✅ Emails réels trouvés: {results['emails_found']}")
        print(f"🔮 Emails probables: {results['emails_probable']}")
        print(f"💾 Prospects sauvegardés: {results['saved']}")
        print(f"{'='*60}\n")
        
        return results
    
    def get_prospects_for_campaign(self, status: str = 'nouveau', limit: int = None) -> List[Dict]:
        """Récupère les prospects pour une campagne email"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        query = "SELECT * FROM prospects WHERE status = ?"
        params = [status]
        
        if limit:
            query += " LIMIT ?"
            params.append(limit)
        
        cursor.execute(query, params)
        prospects = [dict(row) for row in cursor.fetchall()]
        
        conn.close()
        return prospects


if __name__ == "__main__":
    # Test de l'agent
    agent = ProspectingAgent()
    
    # Liste des types de commerces prioritaires
    business_types = [
        "restaurant",
        "pizzeria",
        "coiffeur",
        "garage automobile",
        "boulangerie",
        "pressing"
    ]
    
    # Prospecte Courtry (exemple de ta ville)
    results = agent.prospect_city(
        city="Courtry",
        postal_code="77181",
        business_types=business_types
    )
