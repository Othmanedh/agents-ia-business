"""
Module d'Export des Prospects
Génère des rapports Excel et CSV
"""

import sqlite3
import csv
import json
from datetime import datetime
from typing import List, Dict

class ProspectExporter:
    """Exporte les prospects dans différents formats"""
    
    def __init__(self, db_path: str = "data/prospects.db"):
        self.db_path = db_path
    
    def export_to_csv(self, filename: str = None, status: str = None) -> str:
        """Exporte les prospects en CSV"""
        
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"prospects_export_{timestamp}.csv"
        
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        # Requête
        if status:
            cursor.execute("SELECT * FROM prospects WHERE status = ?", (status,))
        else:
            cursor.execute("SELECT * FROM prospects")
        
        prospects = cursor.fetchall()
        
        if not prospects:
            print("⚠️  Aucun prospect à exporter")
            return None
        
        # Écriture CSV
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            
            # Headers
            writer.writerow([
                'ID', 'Nom Commerce', 'Type', 'Adresse', 'Ville', 'Code Postal',
                'Téléphone', 'Site Web', 'Email', 'Confiance Email', 'Statut',
                'Notes', 'Date Création', 'Date MAJ'
            ])
            
            # Données
            for p in prospects:
                writer.writerow([
                    p['id'], p['business_name'], p['business_type'],
                    p['address'], p['city'], p['postal_code'],
                    p['phone'], p['website'], p['email'],
                    p['email_confidence'], p['status'], p['notes'],
                    p['created_at'], p['updated_at']
                ])
        
        conn.close()
        
        print(f"✅ Export CSV créé: {filename}")
        print(f"   Nombre de prospects: {len(prospects)}")
        
        return filename
    
    def export_campaign_results(self, filename: str = None) -> str:
        """Exporte les résultats des campagnes email"""
        
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"campagne_resultats_{timestamp}.csv"
        
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT 
                p.business_name,
                p.business_type,
                p.city,
                p.email,
                ec.subject,
                ec.sent_at,
                ec.opened,
                ec.clicked,
                ec.replied
            FROM email_campaigns ec
            JOIN prospects p ON ec.prospect_id = p.id
            ORDER BY ec.sent_at DESC
        """)
        
        campaigns = cursor.fetchall()
        
        if not campaigns:
            print("⚠️  Aucune campagne à exporter")
            return None
        
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            
            writer.writerow([
                'Nom Commerce', 'Type', 'Ville', 'Email', 'Sujet',
                'Date Envoi', 'Ouvert', 'Cliqué', 'Répondu'
            ])
            
            for c in campaigns:
                writer.writerow([
                    c['business_name'], c['business_type'], c['city'],
                    c['email'], c['subject'], c['sent_at'],
                    'Oui' if c['opened'] else 'Non',
                    'Oui' if c['clicked'] else 'Non',
                    'Oui' if c['replied'] else 'Non'
                ])
        
        conn.close()
        
        print(f"✅ Export campagnes créé: {filename}")
        print(f"   Nombre d'emails: {len(campaigns)}")
        
        return filename
    
    def generate_weekly_report(self) -> Dict:
        """Génère un rapport hebdomadaire"""
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Prospects ajoutés cette semaine
        cursor.execute("""
            SELECT COUNT(*) 
            FROM prospects 
            WHERE created_at >= datetime('now', '-7 days')
        """)
        new_this_week = cursor.fetchone()[0]
        
        # Emails envoyés cette semaine
        cursor.execute("""
            SELECT COUNT(*) 
            FROM email_campaigns 
            WHERE sent_at >= datetime('now', '-7 days')
        """)
        sent_this_week = cursor.fetchone()[0]
        
        # Réponses cette semaine
        cursor.execute("""
            SELECT COUNT(*) 
            FROM email_campaigns 
            WHERE replied = 1 
            AND sent_at >= datetime('now', '-7 days')
        """)
        replies_this_week = cursor.fetchone()[0]
        
        # Par ville
        cursor.execute("""
            SELECT city, COUNT(*) as count
            FROM prospects
            WHERE created_at >= datetime('now', '-7 days')
            GROUP BY city
            ORDER BY count DESC
        """)
        by_city = dict(cursor.fetchall())
        
        # Par type
        cursor.execute("""
            SELECT business_type, COUNT(*) as count
            FROM prospects
            WHERE created_at >= datetime('now', '-7 days')
            GROUP BY business_type
            ORDER BY count DESC
        """)
        by_type = dict(cursor.fetchall())
        
        conn.close()
        
        report = {
            'period': 'Semaine dernière',
            'new_prospects': new_this_week,
            'emails_sent': sent_this_week,
            'replies_received': replies_this_week,
            'conversion_rate': f"{(replies_this_week/sent_this_week*100):.1f}%" if sent_this_week > 0 else "0%",
            'by_city': by_city,
            'by_type': by_type,
            'generated_at': datetime.now().isoformat()
        }
        
        return report
    
    def print_weekly_report(self):
        """Affiche le rapport hebdomadaire"""
        
        report = self.generate_weekly_report()
        
        print("\n" + "="*60)
        print("📊 RAPPORT HEBDOMADAIRE")
        print("="*60)
        print(f"📅 Période: {report['period']}")
        print(f"🆕 Nouveaux prospects: {report['new_prospects']}")
        print(f"📧 Emails envoyés: {report['emails_sent']}")
        print(f"💬 Réponses reçues: {report['replies_received']}")
        print(f"📈 Taux de conversion: {report['conversion_rate']}")
        
        if report['by_city']:
            print(f"\n🏙️  Par ville:")
            for city, count in list(report['by_city'].items())[:5]:
                print(f"   • {city}: {count}")
        
        if report['by_type']:
            print(f"\n🏪 Par type:")
            for biz_type, count in list(report['by_type'].items())[:5]:
                print(f"   • {biz_type}: {count}")
        
        print("="*60 + "\n")
    
    def export_for_cold_calling(self, filename: str = None) -> str:
        """
        Exporte une liste optimisée pour les appels téléphoniques
        (Uniquement les prospects avec téléphone)
        """
        
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"liste_appels_{timestamp}.csv"
        
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT * FROM prospects 
            WHERE phone IS NOT NULL 
            AND phone != ''
            AND status = 'nouveau'
            ORDER BY city, business_type
        """)
        
        prospects = cursor.fetchall()
        conn.close()
        
        if not prospects:
            print("⚠️  Aucun prospect avec téléphone")
            return None
        
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            
            writer.writerow([
                'Nom', 'Type', 'Ville', 'Téléphone', 'Adresse',
                'Notes Appel', 'Résultat', 'Rappel'
            ])
            
            for p in prospects:
                writer.writerow([
                    p['business_name'], p['business_type'], p['city'],
                    p['phone'], p['address'], '', '', ''
                ])
        
        print(f"✅ Liste d'appels créée: {filename}")
        print(f"   Nombre de prospects: {len(prospects)}")
        
        return filename


if __name__ == "__main__":
    # Test de l'export
    exporter = ProspectExporter()
    
    print("🔧 Test des exports...\n")
    
    # Export CSV complet
    exporter.export_to_csv("test_prospects.csv")
    
    # Export pour appels
    exporter.export_for_cold_calling("test_appels.csv")
    
    # Rapport hebdomadaire
    exporter.print_weekly_report()
