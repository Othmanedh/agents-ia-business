"""
Agent IA Expert SEO
Analyse et optimise le SEO d'un site web quotidiennement
"""

import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse, urljoin
import json
import time
from datetime import datetime
from typing import Dict, List
import sqlite3
import os

class AgentSEOExpert:
    """Agent IA qui analyse et optimise le SEO quotidiennement"""
    
    def __init__(self, site_url: str, db_path: str = "data/seo_tracking.db"):
        self.site_url = site_url.rstrip('/')
        self.domain = urlparse(site_url).netloc
        self.db_path = db_path
        
        self.init_database()
        
        print(f"🔍 Agent SEO Expert initialisé pour: {self.site_url}")
    
    def init_database(self):
        """Initialise la base de données SQLite"""
        os.makedirs(os.path.dirname(self.db_path) if os.path.dirname(self.db_path) else ".", exist_ok=True)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Table des analyses quotidiennes
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS daily_analysis (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                analysis_date DATE NOT NULL,
                overall_score INTEGER,
                total_pages INTEGER,
                pages_with_issues INTEGER,
                total_keywords INTEGER,
                avg_page_speed REAL,
                mobile_friendly BOOLEAN,
                https_enabled BOOLEAN,
                sitemap_exists BOOLEAN,
                robots_txt_exists BOOLEAN,
                analysis_data TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Table des mots-clés suivis
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS keywords_tracking (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                keyword TEXT NOT NULL,
                page_url TEXT,
                position INTEGER,
                search_volume INTEGER,
                difficulty INTEGER,
                in_title BOOLEAN,
                in_meta BOOLEAN,
                in_h1 BOOLEAN,
                in_content BOOLEAN,
                density REAL,
                tracked_date DATE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Table des recommandations
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS recommendations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                page_url TEXT,
                issue_type TEXT,
                priority TEXT,
                title TEXT,
                description TEXT,
                solution TEXT,
                status TEXT DEFAULT 'pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                resolved_at TIMESTAMP
            )
        """)
        
        # Table des tâches pour l'agent exécuteur
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS seo_tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                recommendation_id INTEGER,
                task_type TEXT,
                page_url TEXT,
                action TEXT,
                parameters TEXT,
                priority INTEGER,
                status TEXT DEFAULT 'pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                executed_at TIMESTAMP,
                FOREIGN KEY (recommendation_id) REFERENCES recommendations(id)
            )
        """)
        
        conn.commit()
        conn.close()
        
        print("✅ Base de données SEO initialisée")
    
    def crawl_site(self) -> List[str]:
        """Crawle le site pour récupérer toutes les URLs"""
        print(f"\n🕷️  Crawling du site {self.site_url}...")
        
        visited = set()
        to_visit = [self.site_url]
        pages = []
        
        while to_visit and len(visited) < 50:  # Limite à 50 pages
            url = to_visit.pop(0)
            
            if url in visited:
                continue
            
            try:
                response = requests.get(url, timeout=10)
                if response.status_code != 200:
                    continue
                
                visited.add(url)
                pages.append(url)
                
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Trouve tous les liens internes
                for link in soup.find_all('a', href=True):
                    href = link['href']
                    full_url = urljoin(url, href)
                    
                    # Garde seulement les liens du même domaine
                    if urlparse(full_url).netloc == self.domain:
                        if full_url not in visited and full_url not in to_visit:
                            to_visit.append(full_url)
                
                time.sleep(0.5)  # Rate limiting
                
            except Exception as e:
                print(f"   ⚠️  Erreur crawl {url}: {str(e)}")
                continue
        
        print(f"   ✅ {len(pages)} pages trouvées")
        return pages
    
    def analyze_page_seo(self, url: str) -> Dict:
        """Analyse SEO d'une page"""
        try:
            response = requests.get(url, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Analyse de base
            title = soup.find('title')
            title_text = title.text if title else ""
            
            meta_desc = soup.find('meta', attrs={'name': 'description'})
            meta_desc_text = meta_desc['content'] if meta_desc and meta_desc.get('content') else ""
            
            h1_tags = soup.find_all('h1')
            h1_texts = [h1.text.strip() for h1 in h1_tags]
            
            h2_tags = soup.find_all('h2')
            
            # Images sans alt
            images = soup.find_all('img')
            images_without_alt = [img for img in images if not img.get('alt')]
            
            # Liens
            links = soup.find_all('a')
            internal_links = []
            external_links = []
            
            for link in links:
                href = link.get('href', '')
                if href:
                    full_url = urljoin(url, href)
                    if urlparse(full_url).netloc == self.domain:
                        internal_links.append(full_url)
                    else:
                        external_links.append(full_url)
            
            # Calcul du score
            score = 100
            issues = []
            
            # Vérifications
            if not title_text:
                score -= 15
                issues.append({"type": "critical", "issue": "Pas de balise <title>"})
            elif len(title_text) < 30 or len(title_text) > 60:
                score -= 10
                issues.append({"type": "warning", "issue": f"Titre trop court/long ({len(title_text)} car)"})
            
            if not meta_desc_text:
                score -= 15
                issues.append({"type": "critical", "issue": "Pas de meta description"})
            elif len(meta_desc_text) < 120 or len(meta_desc_text) > 160:
                score -= 10
                issues.append({"type": "warning", "issue": f"Meta description trop courte/longue ({len(meta_desc_text)} car)"})
            
            if len(h1_tags) == 0:
                score -= 15
                issues.append({"type": "critical", "issue": "Pas de balise <h1>"})
            elif len(h1_tags) > 1:
                score -= 10
                issues.append({"type": "warning", "issue": f"{len(h1_tags)} balises <h1> (devrait être 1)"})
            
            if len(images_without_alt) > 0:
                score -= 5
                issues.append({"type": "warning", "issue": f"{len(images_without_alt)} images sans attribut alt"})
            
            if len(internal_links) < 3:
                score -= 5
                issues.append({"type": "info", "issue": "Peu de liens internes (maillage faible)"})
            
            return {
                'url': url,
                'score': max(0, score),
                'title': title_text,
                'title_length': len(title_text),
                'meta_description': meta_desc_text,
                'meta_desc_length': len(meta_desc_text),
                'h1_count': len(h1_tags),
                'h1_texts': h1_texts,
                'h2_count': len(h2_tags),
                'total_images': len(images),
                'images_without_alt': len(images_without_alt),
                'internal_links_count': len(internal_links),
                'external_links_count': len(external_links),
                'issues': issues,
                'word_count': len(soup.get_text().split())
            }
            
        except Exception as e:
            return {
                'url': url,
                'score': 0,
                'error': str(e),
                'issues': [{"type": "error", "issue": f"Erreur d'analyse: {str(e)}"}]
            }
    
    def analyze_keywords(self, url: str, keywords: List[str]) -> Dict:
        """Analyse la présence et optimisation des mots-clés"""
        try:
            response = requests.get(url, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            title = soup.find('title')
            title_text = title.text.lower() if title else ""
            
            meta_desc = soup.find('meta', attrs={'name': 'description'})
            meta_desc_text = meta_desc['content'].lower() if meta_desc and meta_desc.get('content') else ""
            
            h1 = soup.find('h1')
            h1_text = h1.text.lower() if h1 else ""
            
            content = soup.get_text().lower()
            word_count = len(content.split())
            
            results = []
            
            for keyword in keywords:
                kw_lower = keyword.lower()
                
                # Présence
                in_title = kw_lower in title_text
                in_meta = kw_lower in meta_desc_text
                in_h1 = kw_lower in h1_text
                in_content = kw_lower in content
                
                # Densité
                kw_count = content.count(kw_lower)
                density = (kw_count / word_count * 100) if word_count > 0 else 0
                
                # Score d'optimisation
                optimization_score = 0
                if in_title: optimization_score += 30
                if in_meta: optimization_score += 25
                if in_h1: optimization_score += 25
                if 1 <= density <= 3: optimization_score += 20  # Densité optimale 1-3%
                
                results.append({
                    'keyword': keyword,
                    'in_title': in_title,
                    'in_meta': in_meta,
                    'in_h1': in_h1,
                    'in_content': in_content,
                    'count': kw_count,
                    'density': round(density, 2),
                    'optimization_score': optimization_score
                })
            
            return {'url': url, 'keywords': results}
            
        except Exception as e:
            return {'url': url, 'error': str(e), 'keywords': []}
    
    def check_technical_seo(self) -> Dict:
        """Vérifie les aspects techniques du SEO"""
        print("\n🔧 Vérification technique...")
        
        results = {
            'https_enabled': self.site_url.startswith('https://'),
            'sitemap_exists': False,
            'robots_txt_exists': False,
            'page_speed': None
        }
        
        # Vérifie sitemap.xml
        try:
            sitemap_url = f"{self.site_url}/sitemap.xml"
            response = requests.get(sitemap_url, timeout=5)
            results['sitemap_exists'] = response.status_code == 200
        except:
            pass
        
        # Vérifie robots.txt
        try:
            robots_url = f"{self.site_url}/robots.txt"
            response = requests.get(robots_url, timeout=5)
            results['robots_txt_exists'] = response.status_code == 200
        except:
            pass
        
        # Simule page speed (en production, utiliser Google PageSpeed API)
        try:
            start = time.time()
            requests.get(self.site_url, timeout=10)
            load_time = time.time() - start
            results['page_speed'] = round(load_time, 2)
        except:
            results['page_speed'] = None
        
        return results
    
    def generate_recommendations(self, page_analysis: Dict) -> List[Dict]:
        """Génère des recommandations d'optimisation"""
        recommendations = []
        
        for issue in page_analysis.get('issues', []):
            priority = {
                'critical': 'HIGH',
                'warning': 'MEDIUM',
                'info': 'LOW'
            }.get(issue['type'], 'LOW')
            
            # Crée une recommandation détaillée
            if "Pas de balise <title>" in issue['issue']:
                recommendations.append({
                    'page_url': page_analysis['url'],
                    'issue_type': 'missing_title',
                    'priority': 'HIGH',
                    'title': 'Balise <title> manquante',
                    'description': 'La page n\'a pas de balise <title>, essentielle pour le SEO',
                    'solution': 'Ajouter une balise <title> entre 30-60 caractères avec le mot-clé principal'
                })
            
            elif "meta description" in issue['issue']:
                recommendations.append({
                    'page_url': page_analysis['url'],
                    'issue_type': 'meta_description',
                    'priority': priority,
                    'title': 'Problème de meta description',
                    'description': issue['issue'],
                    'solution': 'Créer/modifier la meta description (120-160 caractères)'
                })
            
            elif "h1" in issue['issue']:
                recommendations.append({
                    'page_url': page_analysis['url'],
                    'issue_type': 'h1_tag',
                    'priority': 'HIGH',
                    'title': 'Problème de balise H1',
                    'description': issue['issue'],
                    'solution': 'Assurer qu\'il y a exactement 1 balise H1 avec le mot-clé principal'
                })
            
            elif "images sans alt" in issue['issue']:
                recommendations.append({
                    'page_url': page_analysis['url'],
                    'issue_type': 'image_alt',
                    'priority': 'MEDIUM',
                    'title': 'Images sans attribut alt',
                    'description': issue['issue'],
                    'solution': f'Ajouter des attributs alt descriptifs aux {page_analysis.get("images_without_alt", 0)} images'
                })
        
        return recommendations
    
    def save_recommendations(self, recommendations: List[Dict]):
        """Sauvegarde les recommandations dans la BDD"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        for rec in recommendations:
            cursor.execute("""
                INSERT INTO recommendations (
                    page_url, issue_type, priority, title, description, solution
                ) VALUES (?, ?, ?, ?, ?, ?)
            """, (
                rec['page_url'], rec['issue_type'], rec['priority'],
                rec['title'], rec['description'], rec['solution']
            ))
        
        conn.commit()
        conn.close()
    
    def create_seo_tasks(self, recommendations: List[Dict]):
        """Crée des tâches pour l'agent exécuteur"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        for rec in recommendations:
            # Récupère l'ID de la recommandation
            cursor.execute("""
                SELECT id FROM recommendations 
                WHERE page_url = ? AND issue_type = ? 
                ORDER BY created_at DESC LIMIT 1
            """, (rec['page_url'], rec['issue_type']))
            
            rec_id = cursor.fetchone()
            if not rec_id:
                continue
            
            rec_id = rec_id[0]
            
            # Crée la tâche correspondante
            task_type = rec['issue_type']
            priority_map = {'HIGH': 1, 'MEDIUM': 2, 'LOW': 3}
            priority = priority_map.get(rec['priority'], 3)
            
            # Définit l'action selon le type
            action = self._get_action_for_issue(rec)
            
            cursor.execute("""
                INSERT INTO seo_tasks (
                    recommendation_id, task_type, page_url, 
                    action, parameters, priority
                ) VALUES (?, ?, ?, ?, ?, ?)
            """, (
                rec_id, task_type, rec['page_url'],
                action, json.dumps(rec), priority
            ))
        
        conn.commit()
        conn.close()
    
    def _get_action_for_issue(self, rec: Dict) -> str:
        """Détermine l'action à effectuer selon le type d'issue"""
        actions = {
            'missing_title': 'add_title_tag',
            'meta_description': 'update_meta_description',
            'h1_tag': 'fix_h1_structure',
            'image_alt': 'add_alt_attributes',
            'internal_linking': 'improve_internal_links',
            'keyword_optimization': 'optimize_keyword_placement'
        }
        return actions.get(rec['issue_type'], 'manual_review')
    
    def run_daily_analysis(self, keywords: List[str] = None):
        """Lance l'analyse quotidienne complète"""
        print(f"\n{'='*70}")
        print(f"🔍 ANALYSE SEO QUOTIDIENNE - {datetime.now().strftime('%d/%m/%Y %H:%M')}")
        print(f"🌐 Site: {self.site_url}")
        print(f"{'='*70}\n")
        
        # 1. Crawl du site
        pages = self.crawl_site()
        
        # 2. Analyse technique
        tech_results = self.check_technical_seo()
        print(f"\n✅ HTTPS: {'Oui' if tech_results['https_enabled'] else 'Non'}")
        print(f"✅ Sitemap: {'Oui' if tech_results['sitemap_exists'] else 'Non'}")
        print(f"✅ Robots.txt: {'Oui' if tech_results['robots_txt_exists'] else 'Non'}")
        if tech_results['page_speed']:
            print(f"⚡ Temps de chargement: {tech_results['page_speed']}s")
        
        # 3. Analyse de chaque page
        print(f"\n📄 Analyse des pages...")
        all_recommendations = []
        total_score = 0
        pages_with_issues = 0
        
        for i, page_url in enumerate(pages[:10], 1):  # Limite à 10 pages
            print(f"\n   [{i}/{min(len(pages), 10)}] {page_url}")
            
            analysis = self.analyze_page_seo(page_url)
            total_score += analysis.get('score', 0)
            
            if analysis.get('issues'):
                pages_with_issues += 1
                print(f"      Score: {analysis['score']}/100")
                for issue in analysis['issues'][:3]:
                    print(f"      ⚠️  {issue['issue']}")
                
                # Génère recommandations
                recs = self.generate_recommendations(analysis)
                all_recommendations.extend(recs)
            
            # Analyse des mots-clés si fournis
            if keywords:
                kw_analysis = self.analyze_keywords(page_url, keywords)
                for kw_result in kw_analysis.get('keywords', []):
                    if kw_result['optimization_score'] < 50:
                        all_recommendations.append({
                            'page_url': page_url,
                            'issue_type': 'keyword_optimization',
                            'priority': 'MEDIUM',
                            'title': f'Optimisation mot-clé: {kw_result["keyword"]}',
                            'description': f'Score d\'optimisation: {kw_result["optimization_score"]}/100',
                            'solution': f'Améliorer la présence de "{kw_result["keyword"]}" dans title/meta/h1'
                        })
            
            time.sleep(0.5)
        
        # 4. Sauvegarde des recommandations
        if all_recommendations:
            print(f"\n💡 {len(all_recommendations)} recommandations générées")
            self.save_recommendations(all_recommendations)
            self.create_seo_tasks(all_recommendations)
        
        # 5. Score global
        avg_score = total_score / len(pages) if pages else 0
        
        # 6. Sauvegarde de l'analyse
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO daily_analysis (
                analysis_date, overall_score, total_pages, pages_with_issues,
                total_keywords, avg_page_speed, https_enabled, 
                sitemap_exists, robots_txt_exists, analysis_data
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            datetime.now().date(), round(avg_score), len(pages), pages_with_issues,
            len(keywords) if keywords else 0, tech_results.get('page_speed'),
            tech_results['https_enabled'], tech_results['sitemap_exists'],
            tech_results['robots_txt_exists'], json.dumps({'pages': pages[:10]})
        ))
        
        conn.commit()
        conn.close()
        
        # 7. Résumé
        print(f"\n{'='*70}")
        print(f"📊 RÉSUMÉ DE L'ANALYSE")
        print(f"{'='*70}")
        print(f"📄 Pages analysées: {len(pages)}")
        print(f"⚠️  Pages avec problèmes: {pages_with_issues}")
        print(f"📊 Score moyen: {round(avg_score)}/100")
        print(f"💡 Recommandations: {len(all_recommendations)}")
        print(f"✅ Tâches créées pour l'agent exécuteur")
        print(f"{'='*70}\n")
        
        return {
            'total_pages': len(pages),
            'pages_with_issues': pages_with_issues,
            'avg_score': round(avg_score),
            'recommendations_count': len(all_recommendations)
        }


if __name__ == "__main__":
    # Test de l'agent
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python seo_expert.py <url_du_site> [mots-clés]")
        print("Exemple: python seo_expert.py https://exemple.fr 'pizza' 'livraison' 'restaurant'")
        sys.exit(1)
    
    site_url = sys.argv[1]
    keywords = sys.argv[2:] if len(sys.argv) > 2 else []
    
    agent = AgentSEOExpert(site_url)
    agent.run_daily_analysis(keywords)
