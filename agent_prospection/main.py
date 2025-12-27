"""
Agent IA de Prospection - Module Principal
Orchestre tous les modules pour automatiser la prospection
"""

import sys
import os
from datetime import datetime
from typing import List, Dict

# Ajoute le dossier app au path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))

from prospector import ProspectingAgent
from email_generator import AIEmailGenerator
from email_sender import EmailSender
from auto_reporter import AutoReporter

class ProspectionOrchestrator:
    """
    Orchestrateur principal qui coordonne:
    1. La prospection (recherche de commerces)
    2. La génération d'emails personnalisés
    3. L'envoi automatique
    """
    
    def __init__(self):
        self.prospector = ProspectingAgent()
        self.email_generator = AIEmailGenerator()
        self.email_sender = EmailSender()
        self.reporter = AutoReporter()
        
        print("🤖 Agent IA de Prospection initialisé")
    
    def run_full_prospection(self, 
                            cities: List[Dict],
                            business_types: List[str],
                            send_emails: bool = False,
                            dry_run: bool = True):
        """
        Lance une prospection complète:
        1. Recherche les commerces dans chaque ville
        2. Trouve/génère les emails
        3. Génère des messages personnalisés
        4. Envoie les emails (si send_emails=True)
        """
        
        print("\n" + "="*70)
        print("🚀 LANCEMENT DE LA PROSPECTION AUTOMATIQUE")
        print("="*70)
        print(f"📍 Villes ciblées: {len(cities)}")
        print(f"🏪 Types de commerces: {', '.join(business_types)}")
        print(f"📧 Envoi d'emails: {'OUI' if send_emails else 'NON'}")
        print(f"🧪 Mode test: {'OUI' if dry_run else 'NON'}")
        print("="*70 + "\n")
        
        all_results = []
        
        # Étape 1: Prospecte chaque ville
        for city_info in cities:
            city = city_info['city']
            postal_code = city_info['postal_code']
            
            results = self.prospector.prospect_city(
                city=city,
                postal_code=postal_code,
                business_types=business_types
            )
            
            all_results.append(results)
        
        # Étape 2: Récupère tous les nouveaux prospects
        prospects = self.prospector.get_prospects_for_campaign(status='nouveau')
        
        print(f"\n📊 Total de prospects à contacter: {len(prospects)}")
        
        if not prospects:
            print("⚠️  Aucun prospect trouvé")
            return
        
        # Étape 3: Génère les emails personnalisés
        prospects_with_emails = self.email_generator.batch_generate(
            prospects,
            use_ai=False  # Utilise les templates simples
        )
        
        # Étape 4: Envoie les emails (si demandé)
        if send_emails:
            campaign_results = self.email_sender.send_campaign(
                prospects_with_emails,
                delay_seconds=60,  # 1 minute entre chaque email
                dry_run=dry_run
            )
            
            return {
                'prospection_results': all_results,
                'campaign_results': campaign_results
            }
        else:
            print("\n💡 Emails générés mais pas envoyés")
            print("   Pour envoyer, relance avec send_emails=True")
            
            # Affiche un aperçu du premier email
            if prospects_with_emails:
                print("\n" + "="*70)
                print("📧 APERÇU DU PREMIER EMAIL")
                print("="*70)
                first = prospects_with_emails[0]
                print(f"Destinataire: {first['prospect']['business_name']}")
                print(f"Email: {first['prospect']['email']}")
                print(f"\nSujet: {first['email']['subject']}")
                print("\n" + "-"*70)
                print(first['email']['message'])
                print("="*70 + "\n")
            
            # Génère le rapport quotidien automatiquement
            print("\n📊 Génération du rapport quotidien automatique...")
            self.reporter.run_daily_update()
            
            return {
                'prospection_results': all_results,
                'emails_ready': len(prospects_with_emails)
            }
    
    def run_city_prospection_only(self, city: str, postal_code: str, 
                                  business_types: List[str]) -> Dict:
        """Lance uniquement la prospection d'une ville (sans envoi d'emails)"""
        return self.prospector.prospect_city(city, postal_code, business_types)
    
    def send_prepared_campaign(self, dry_run: bool = True) -> Dict:
        """Envoie les emails aux prospects déjà identifiés"""
        
        # Récupère les prospects non contactés
        prospects = self.prospector.get_prospects_for_campaign(status='nouveau')
        
        if not prospects:
            print("⚠️  Aucun prospect à contacter")
            return {}
        
        # Génère les emails
        prospects_with_emails = self.email_generator.batch_generate(prospects)
        
        # Envoie
        return self.email_sender.send_campaign(
            prospects_with_emails,
            delay_seconds=60,
            dry_run=dry_run
        )
    
    def get_dashboard_stats(self) -> Dict:
        """Récupère les statistiques pour le dashboard"""
        import sqlite3
        
        conn = sqlite3.connect(self.prospector.db_path)
        cursor = conn.cursor()
        
        # Prospects par statut
        cursor.execute("""
            SELECT status, COUNT(*) 
            FROM prospects 
            GROUP BY status
        """)
        status_counts = dict(cursor.fetchall())
        
        # Prospects par ville
        cursor.execute("""
            SELECT city, COUNT(*) 
            FROM prospects 
            GROUP BY city
            ORDER BY COUNT(*) DESC
            LIMIT 10
        """)
        city_counts = dict(cursor.fetchall())
        
        # Prospects par type
        cursor.execute("""
            SELECT business_type, COUNT(*) 
            FROM prospects 
            GROUP BY business_type
            ORDER BY COUNT(*) DESC
        """)
        type_counts = dict(cursor.fetchall())
        
        # Emails avec confiance élevée
        cursor.execute("""
            SELECT COUNT(*) 
            FROM prospects 
            WHERE email_confidence = 'high'
        """)
        high_confidence = cursor.fetchone()[0]
        
        # Total prospects
        cursor.execute("SELECT COUNT(*) FROM prospects")
        total = cursor.fetchone()[0]
        
        conn.close()
        
        return {
            'total_prospects': total,
            'high_confidence_emails': high_confidence,
            'by_status': status_counts,
            'by_city': city_counts,
            'by_type': type_counts
        }
    
    def print_dashboard(self):
        """Affiche un dashboard des statistiques"""
        stats = self.get_dashboard_stats()
        
        print("\n" + "="*70)
        print("📊 TABLEAU DE BORD - PROSPECTION")
        print("="*70)
        print(f"\n🎯 Total prospects: {stats['total_prospects']}")
        print(f"✅ Emails haute confiance: {stats['high_confidence_emails']}")
        
        print("\n📈 Par statut:")
        for status, count in stats['by_status'].items():
            print(f"   • {status}: {count}")
        
        print("\n🏙️  Top 5 villes:")
        for i, (city, count) in enumerate(list(stats['by_city'].items())[:5], 1):
            print(f"   {i}. {city}: {count} prospects")
        
        print("\n🏪 Par type de commerce:")
        for biz_type, count in list(stats['by_type'].items())[:5]:
            print(f"   • {biz_type}: {count}")
        
        print("\n" + "="*70 + "\n")


def main():
    """Fonction principale pour lancer l'agent"""
    
    orchestrator = ProspectionOrchestrator()
    
    # Configuration: villes à prospecter
    cities_to_prospect = [
        {'city': 'Courtry', 'postal_code': '77181'},
        {'city': 'Chelles', 'postal_code': '77500'},
        # Ajoute d'autres villes ici
    ]
    
    # Types de commerces prioritaires (basé sur ton étude de marché)
    target_businesses = [
        "restaurant",
        "pizzeria", 
        "coiffeur",
        "garage automobile",
        "boulangerie",
        "pressing",
        "institut de beauté"
    ]
    
    # CHOIX 1: Prospection + Génération emails (SANS envoi)
    print("\n🎯 Option choisie: Prospection + Génération (sans envoi)")
    results = orchestrator.run_full_prospection(
        cities=cities_to_prospect,
        business_types=target_businesses,
        send_emails=False,  # Ne envoie pas encore
        dry_run=True
    )
    
    # Affiche le dashboard
    orchestrator.print_dashboard()
    
    # CHOIX 2: Pour envoyer les emails plus tard
    # orchestrator.send_prepared_campaign(dry_run=True)  # dry_run=False pour vraiment envoyer


if __name__ == "__main__":
    main()
