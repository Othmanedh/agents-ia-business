"""
Agent IA Exécuteur SEO
Applique automatiquement les recommandations de l'Agent SEO Expert
"""

import sqlite3
import json
import os
from datetime import datetime
from typing import Dict, List
from bs4 import BeautifulSoup
import requests
import shutil
from pathlib import Path

class AgentSEOExecuteur:
    """Agent qui exécute les tâches SEO automatiquement"""
    
    def __init__(self, db_path: str = "data/seo_tracking.db", 
                 site_files_path: str = "site_files"):
        self.db_path = db_path
        self.site_files_path = site_files_path
        
        # Crée le dossier pour les fichiers du site
        os.makedirs(site_files_path, exist_ok=True)
        os.makedirs(f"{site_files_path}/backups", exist_ok=True)
        
        print(f"🤖 Agent SEO Exécuteur initialisé")
        print(f"📁 Fichiers du site: {site_files_path}")
    
    def get_pending_tasks(self, limit: int = 10) -> List[Dict]:
        """Récupère les tâches en attente"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT * FROM seo_tasks 
            WHERE status = 'pending'
            ORDER BY priority ASC, created_at ASC
            LIMIT ?
        """, (limit,))
        
        tasks = [dict(row) for row in cursor.fetchall()]
        conn.close()
        
        return tasks
    
    def backup_file(self, file_path: str) -> str:
        """Crée une sauvegarde du fichier avant modification"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = os.path.basename(file_path)
        backup_path = f"{self.site_files_path}/backups/{filename}_{timestamp}"
        
        if os.path.exists(file_path):
            shutil.copy2(file_path, backup_path)
            print(f"   💾 Sauvegarde créée: {backup_path}")
            return backup_path
        
        return None
    
    def add_title_tag(self, file_path: str, title_text: str) -> bool:
        """Ajoute ou modifie la balise <title>"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                soup = BeautifulSoup(f.read(), 'html.parser')
            
            # Trouve ou crée le <head>
            head = soup.find('head')
            if not head:
                head = soup.new_tag('head')
                if soup.html:
                    soup.html.insert(0, head)
                else:
                    soup.insert(0, head)
            
            # Trouve ou crée le <title>
            title = soup.find('title')
            if title:
                title.string = title_text
            else:
                title = soup.new_tag('title')
                title.string = title_text
                head.insert(0, title)
            
            # Sauvegarde
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(str(soup.prettify()))
            
            print(f"   ✅ Title ajouté: '{title_text}'")
            return True
            
        except Exception as e:
            print(f"   ❌ Erreur: {str(e)}")
            return False
    
    def update_meta_description(self, file_path: str, description: str) -> bool:
        """Ajoute ou met à jour la meta description"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                soup = BeautifulSoup(f.read(), 'html.parser')
            
            head = soup.find('head')
            if not head:
                head = soup.new_tag('head')
                if soup.html:
                    soup.html.insert(0, head)
                else:
                    soup.insert(0, head)
            
            # Trouve ou crée la meta description
            meta = soup.find('meta', attrs={'name': 'description'})
            if meta:
                meta['content'] = description
            else:
                meta = soup.new_tag('meta', attrs={'name': 'description', 'content': description})
                head.append(meta)
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(str(soup.prettify()))
            
            print(f"   ✅ Meta description mise à jour")
            return True
            
        except Exception as e:
            print(f"   ❌ Erreur: {str(e)}")
            return False
    
    def fix_h1_structure(self, file_path: str, h1_text: str = None) -> bool:
        """Corrige la structure H1 (assure qu'il y en a exactement 1)"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                soup = BeautifulSoup(f.read(), 'html.parser')
            
            h1_tags = soup.find_all('h1')
            
            if len(h1_tags) == 0:
                # Ajoute un H1 au début du body
                body = soup.find('body')
                if body and h1_text:
                    h1 = soup.new_tag('h1')
                    h1.string = h1_text
                    body.insert(0, h1)
                    print(f"   ✅ H1 ajouté: '{h1_text}'")
            
            elif len(h1_tags) > 1:
                # Garde le premier, convertit les autres en H2
                for h1 in h1_tags[1:]:
                    h1.name = 'h2'
                print(f"   ✅ {len(h1_tags)-1} H1 supplémentaires convertis en H2")
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(str(soup.prettify()))
            
            return True
            
        except Exception as e:
            print(f"   ❌ Erreur: {str(e)}")
            return False
    
    def add_alt_attributes(self, file_path: str) -> bool:
        """Ajoute des attributs alt aux images qui n'en ont pas"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                soup = BeautifulSoup(f.read(), 'html.parser')
            
            images = soup.find_all('img')
            fixed_count = 0
            
            for img in images:
                if not img.get('alt'):
                    # Génère un alt basé sur le src
                    src = img.get('src', '')
                    filename = os.path.basename(src).split('.')[0]
                    alt_text = filename.replace('-', ' ').replace('_', ' ').title()
                    
                    img['alt'] = alt_text
                    fixed_count += 1
            
            if fixed_count > 0:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(str(soup.prettify()))
                
                print(f"   ✅ {fixed_count} attributs alt ajoutés")
                return True
            else:
                print(f"   ℹ️  Aucune image sans alt trouvée")
                return True
            
        except Exception as e:
            print(f"   ❌ Erreur: {str(e)}")
            return False
    
    def optimize_keyword_placement(self, file_path: str, keyword: str) -> bool:
        """Optimise le placement d'un mot-clé"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                soup = BeautifulSoup(f.read(), 'html.parser')
            
            modified = False
            
            # Vérifie et ajoute dans le title si absent
            title = soup.find('title')
            if title and keyword.lower() not in title.text.lower():
                title.string = f"{keyword} - {title.text}"
                modified = True
                print(f"   ✅ Mot-clé ajouté au title")
            
            # Vérifie et ajoute dans la meta description si absent
            meta = soup.find('meta', attrs={'name': 'description'})
            if meta and keyword.lower() not in meta.get('content', '').lower():
                meta['content'] = f"{keyword}. {meta.get('content', '')}"
                modified = True
                print(f"   ✅ Mot-clé ajouté à la meta description")
            
            # Vérifie le H1
            h1 = soup.find('h1')
            if h1 and keyword.lower() not in h1.text.lower():
                h1.string = f"{keyword} - {h1.text}"
                modified = True
                print(f"   ✅ Mot-clé ajouté au H1")
            
            if modified:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(str(soup.prettify()))
            
            return modified
            
        except Exception as e:
            print(f"   ❌ Erreur: {str(e)}")
            return False
    
    def execute_task(self, task: Dict) -> bool:
        """Exécute une tâche SEO"""
        print(f"\n🔧 Tâche #{task['id']}: {task['task_type']}")
        print(f"   Page: {task['page_url']}")
        print(f"   Action: {task['action']}")
        
        # Extrait le nom de fichier de l'URL
        # En production, ceci devrait mapper l'URL vers le vrai fichier
        url_path = task['page_url'].split('/')[-1] or 'index.html'
        file_path = f"{self.site_files_path}/{url_path}"
        
        # Si le fichier n'existe pas, on ne peut pas le modifier
        if not os.path.exists(file_path):
            print(f"   ⚠️  Fichier non trouvé: {file_path}")
            print(f"   ℹ️  Cette tâche nécessite une intervention manuelle")
            return False
        
        # Backup avant modification
        self.backup_file(file_path)
        
        # Exécute l'action
        success = False
        params = json.loads(task['parameters']) if task['parameters'] else {}
        
        if task['action'] == 'add_title_tag':
            # Extrait le titre optimal des paramètres
            title = params.get('solution', '').split('Ajouter une balise <title>')
            title_text = "Titre à définir"  # Par défaut
            success = self.add_title_tag(file_path, title_text)
        
        elif task['action'] == 'update_meta_description':
            desc = "Description à personnaliser (120-160 caractères)"
            success = self.update_meta_description(file_path, desc)
        
        elif task['action'] == 'fix_h1_structure':
            h1_text = params.get('page_url', '').split('/')[-1].replace('-', ' ').title()
            success = self.fix_h1_structure(file_path, h1_text)
        
        elif task['action'] == 'add_alt_attributes':
            success = self.add_alt_attributes(file_path)
        
        elif task['action'] == 'optimize_keyword_placement':
            keyword = params.get('title', '').split(':')[-1].strip()
            success = self.optimize_keyword_placement(file_path, keyword)
        
        else:
            print(f"   ℹ️  Action '{task['action']}' nécessite une intervention manuelle")
            success = False
        
        return success
    
    def mark_task_completed(self, task_id: int, success: bool):
        """Marque une tâche comme terminée"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        status = 'completed' if success else 'failed'
        
        cursor.execute("""
            UPDATE seo_tasks 
            SET status = ?, executed_at = ?
            WHERE id = ?
        """, (status, datetime.now(), task_id))
        
        # Met à jour aussi la recommandation
        cursor.execute("""
            UPDATE recommendations 
            SET status = ?, resolved_at = ?
            WHERE id = (SELECT recommendation_id FROM seo_tasks WHERE id = ?)
        """, (status, datetime.now(), task_id))
        
        conn.commit()
        conn.close()
    
    def run_execution_cycle(self, max_tasks: int = 5):
        """Lance un cycle d'exécution des tâches"""
        print(f"\n{'='*70}")
        print(f"🤖 AGENT SEO EXÉCUTEUR - {datetime.now().strftime('%d/%m/%Y %H:%M')}")
        print(f"{'='*70}\n")
        
        # Récupère les tâches
        tasks = self.get_pending_tasks(limit=max_tasks)
        
        if not tasks:
            print("ℹ️  Aucune tâche en attente")
            return
        
        print(f"📋 {len(tasks)} tâches à exécuter\n")
        
        success_count = 0
        failed_count = 0
        
        for task in tasks:
            success = self.execute_task(task)
            
            if success:
                success_count += 1
                self.mark_task_completed(task['id'], True)
            else:
                failed_count += 1
                self.mark_task_completed(task['id'], False)
            
            print()  # Ligne vide
        
        # Résumé
        print(f"{'='*70}")
        print(f"📊 RÉSUMÉ DE L'EXÉCUTION")
        print(f"{'='*70}")
        print(f"✅ Tâches réussies: {success_count}")
        print(f"❌ Tâches échouées: {failed_count}")
        print(f"📁 Sauvegardes: {self.site_files_path}/backups/")
        print(f"{'='*70}\n")
        
        return {
            'total_tasks': len(tasks),
            'success': success_count,
            'failed': failed_count
        }


if __name__ == "__main__":
    # Test de l'agent
    executeur = AgentSEOExecuteur()
    executeur.run_execution_cycle()
