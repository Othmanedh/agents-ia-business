"""
Configuration d'Automatisation Complète
Agent IA Prospection - Mode Autonome
"""

import schedule
import time
from datetime import datetime, timedelta
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))

from prospector import ProspectingAgent
from email_generator import AIEmailGenerator
from email_sender import EmailSender
from auto_reporter import AutoReporter

# Charge la config
try:
    import config
    CITIES = config.CITIES
    BUSINESS_TYPES = config.BUSINESS_TYPES
    EMAIL_DELAY = config.EMAIL_DELAY
    MAX_EMAILS_PER_DAY = config.MAX_EMAILS_PER_DAY
except ImportError:
    CITIES = [
        {'city': 'Courtry', 'postal_code': '77181'},
        {'city': 'Chelles', 'postal_code': '77500'}
    ]
    BUSINESS_TYPES = ["restaurant", "pizzeria", "coiffeur"]
    EMAIL_DELAY = 60
    MAX_EMAILS_PER_DAY = 50

class AgentProspectionAutonome:
    """Agent IA de Prospection Totalement Autonome"""
    
    def __init__(self):
        self.prospector = ProspectingAgent()
        self.email_generator = AIEmailGenerator()
        self.email_sender = EmailSender()
        self.reporter = AutoReporter()
        
        self.emails_sent_today = 0
        self.last_reset_date = datetime.now().date()
        
        print("🤖 Agent IA Prospection Autonome initialisé")
        print("⚡ Mode: AUTOMATISATION COMPLÈTE")
    
    def reset_daily_counter(self):
        """Réinitialise le compteur quotidien"""
        today = datetime.now().date()
        if today != self.last_reset_date:
            self.emails_sent_today = 0
            self.last_reset_date = today
            print(f"🔄 Compteur quotidien réinitialisé pour {today}")
    
    def prospection_matinale(self):
        """Prospection automatique le matin (9h)"""
        self.reset_daily_counter()
        
        print(f"\n{'='*70}")
        print(f"🌅 PROSPECTION MATINALE - {datetime.now().strftime('%d/%m/%Y %H:%M')}")
        print(f"{'='*70}\n")
        
        # Rotation des villes
        jour = datetime.now().day
        ville_index = (jour - 1) % len(CITIES)
        ville = CITIES[ville_index]
        
        print(f"🎯 Ville du jour: {ville['city']}")
        
        try:
            # Prospecte
            results = self.prospector.prospect_city(
                city=ville['city'],
                postal_code=ville['postal_code'],
                business_types=BUSINESS_TYPES
            )
            
            print(f"\n✅ Prospection matinale terminée: {results['saved']} prospects")
            
            # Génère rapport
            self.reporter.run_daily_update()
            
            # Log
            self._log_success("PROSPECTION_MATINALE", results['saved'])
            
        except Exception as e:
            print(f"❌ Erreur prospection: {str(e)}")
            self._log_error("PROSPECTION_MATINALE", str(e))
    
    def envoi_emails_matin(self):
        """Envoie d'emails le matin (10h30)"""
        self.reset_daily_counter()
        
        if self.emails_sent_today >= MAX_EMAILS_PER_DAY:
            print(f"⚠️  Limite quotidienne atteinte ({MAX_EMAILS_PER_DAY})")
            return
        
        print(f"\n{'='*70}")
        print(f"📧 ENVOI D'EMAILS MATIN - {datetime.now().strftime('%H:%M')}")
        print(f"{'='*70}\n")
        
        try:
            # Récupère prospects non contactés
            prospects = self.prospector.get_prospects_for_campaign(
                status='nouveau',
                limit=min(25, MAX_EMAILS_PER_DAY - self.emails_sent_today)
            )
            
            if not prospects:
                print("ℹ️  Aucun nouveau prospect à contacter")
                return
            
            # Génère emails
            prospects_with_emails = self.email_generator.batch_generate(prospects)
            
            # Envoie (MODE RÉEL - pas dry_run!)
            results = self.email_sender.send_campaign(
                prospects_with_emails,
                delay_seconds=EMAIL_DELAY,
                dry_run=False  # 🚨 ENVOI RÉEL !
            )
            
            self.emails_sent_today += results['sent']
            
            print(f"\n✅ Campagne matin: {results['sent']} emails envoyés")
            
            # Met à jour le rapport
            self.reporter.update_dashboard()
            
            self._log_success("ENVOI_MATIN", results['sent'])
            
        except Exception as e:
            print(f"❌ Erreur envoi: {str(e)}")
            self._log_error("ENVOI_MATIN", str(e))
    
    def envoi_emails_apres_midi(self):
        """Envoie d'emails l'après-midi (15h)"""
        self.reset_daily_counter()
        
        if self.emails_sent_today >= MAX_EMAILS_PER_DAY:
            print(f"⚠️  Limite quotidienne atteinte ({MAX_EMAILS_PER_DAY})")
            return
        
        print(f"\n{'='*70}")
        print(f"📧 ENVOI D'EMAILS APRÈS-MIDI - {datetime.now().strftime('%H:%M')}")
        print(f"{'='*70}\n")
        
        try:
            # Récupère prospects
            remaining = MAX_EMAILS_PER_DAY - self.emails_sent_today
            prospects = self.prospector.get_prospects_for_campaign(
                status='nouveau',
                limit=min(25, remaining)
            )
            
            if not prospects:
                print("ℹ️  Aucun nouveau prospect à contacter")
                return
            
            # Génère et envoie
            prospects_with_emails = self.email_generator.batch_generate(prospects)
            
            results = self.email_sender.send_campaign(
                prospects_with_emails,
                delay_seconds=EMAIL_DELAY,
                dry_run=False  # 🚨 ENVOI RÉEL !
            )
            
            self.emails_sent_today += results['sent']
            
            print(f"\n✅ Campagne après-midi: {results['sent']} emails envoyés")
            print(f"📊 Total aujourd'hui: {self.emails_sent_today}/{MAX_EMAILS_PER_DAY}")
            
            self.reporter.update_dashboard()
            self._log_success("ENVOI_APRES_MIDI", results['sent'])
            
        except Exception as e:
            print(f"❌ Erreur envoi: {str(e)}")
            self._log_error("ENVOI_APRES_MIDI", str(e))
    
    def rapport_fin_journee(self):
        """Génère le rapport de fin de journée (18h)"""
        print(f"\n{'='*70}")
        print(f"📊 RAPPORT FIN DE JOURNÉE - {datetime.now().strftime('%d/%m/%Y %H:%M')}")
        print(f"{'='*70}\n")
        
        try:
            # Met à jour tous les rapports
            self.reporter.run_daily_update()
            
            print(f"\n📧 Emails envoyés aujourd'hui: {self.emails_sent_today}")
            print(f"📂 Rapport disponible: data/rapport_prospection.xlsx")
            
            self._log_success("RAPPORT_JOURNALIER", self.emails_sent_today)
            
        except Exception as e:
            print(f"❌ Erreur rapport: {str(e)}")
            self._log_error("RAPPORT_JOURNALIER", str(e))
    
    def _log_success(self, action: str, data: any):
        """Log de succès"""
        with open('logs/agent_autonome.log', 'a') as f:
            f.write(f"{datetime.now().isoformat()} | SUCCESS | {action} | {data}\n")
    
    def _log_error(self, action: str, error: str):
        """Log d'erreur"""
        with open('logs/agent_autonome.log', 'a') as f:
            f.write(f"{datetime.now().isoformat()} | ERROR | {action} | {error}\n")
    
    def start_autonomous_mode(self):
        """Démarre le mode autonome complet"""
        
        print("\n" + "="*70)
        print("🤖 DÉMARRAGE DU MODE AUTONOME")
        print("="*70)
        print("\n📅 Planning automatique:")
        print("   • 09h00 - Prospection matinale (nouvelle ville)")
        print("   • 10h30 - Envoi d'emails (batch 1)")
        print("   • 15h00 - Envoi d'emails (batch 2)")
        print("   • 18h00 - Rapport de fin de journée")
        print(f"\n📧 Limite quotidienne: {MAX_EMAILS_PER_DAY} emails")
        print(f"⏱️  Délai entre emails: {EMAIL_DELAY}s")
        print("\n🚨 ATTENTION: Mode RÉEL activé (envois d'emails effectifs)")
        print("="*70 + "\n")
        
        # Configure les tâches programmées
        schedule.every().day.at("09:00").do(self.prospection_matinale)
        schedule.every().day.at("10:30").do(self.envoi_emails_matin)
        schedule.every().day.at("15:00").do(self.envoi_emails_apres_midi)
        schedule.every().day.at("18:00").do(self.rapport_fin_journee)
        
        print("⏰ Agent en attente des horaires programmés...")
        print("   (Appuie sur Ctrl+C pour arrêter)\n")
        
        # Boucle infinie
        while True:
            schedule.run_pending()
            time.sleep(60)  # Vérifie chaque minute


def mode_test():
    """Mode test pour vérifier sans envoyer d'emails"""
    agent = AgentProspectionAutonome()
    
    print("\n🧪 MODE TEST\n")
    
    # Test prospection
    agent.prospection_matinale()
    
    # Simule envoi (dry_run reste True en mode test)
    print("\n[MODE TEST] Simulation d'envoi d'emails...")
    prospects = agent.prospector.get_prospects_for_campaign('nouveau', limit=5)
    if prospects:
        prospects_with_emails = agent.email_generator.batch_generate(prospects)
        results = agent.email_sender.send_campaign(
            prospects_with_emails,
            delay_seconds=5,
            dry_run=True  # Mode test !
        )
        print(f"[MODE TEST] Simulé: {results['sent']} emails")
    
    print("\n✅ Test terminé!")


if __name__ == "__main__":
    # Crée les logs
    os.makedirs('logs', exist_ok=True)
    
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        mode_test()
    else:
        # ⚠️ MODE AUTONOME RÉEL
        agent = AgentProspectionAutonome()
        agent.start_autonomous_mode()
