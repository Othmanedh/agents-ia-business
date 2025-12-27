"""
Orchestrateur Principal - 3 Agents IA Autonomes
Coordonne: Agent Prospection + Agent SEO Expert + Agent SEO Exécuteur
"""

import schedule
import time
from datetime import datetime
import sys
import os

# Configure les chemins
sys.path.insert(0, '/home/claude/agent_prospection/app')
sys.path.insert(0, '/home/claude/agent_seo_expert/app')

class OrchestrateurPrincipal:
    """Coordonne les 3 agents IA de manière autonome"""
    
    def __init__(self):
        print("\n" + "="*80)
        print("🤖 ORCHESTRATEUR PRINCIPAL - 3 AGENTS IA AUTONOMES")
        print("="*80)
        print("\n📦 Chargement des agents...")
        
        # Agent 1: Prospection
        try:
            from prospector import ProspectingAgent
            from email_generator import AIEmailGenerator
            from email_sender import EmailSender
            from auto_reporter import AutoReporter
            
            self.prospector = ProspectingAgent()
            self.email_generator = AIEmailGenerator()
            self.email_sender = EmailSender()
            self.reporter = AutoReporter()
            print("   ✅ Agent Prospection chargé")
        except Exception as e:
            print(f"   ❌ Erreur Agent Prospection: {str(e)}")
            self.prospector = None
        
        # Agent 2: SEO Expert
        try:
            from seo_expert import AgentSEOExpert
            self.seo_expert = AgentSEOExpert  # Classe, pas instance (instancié par site)
            print("   ✅ Agent SEO Expert chargé")
        except Exception as e:
            print(f"   ❌ Erreur Agent SEO Expert: {str(e)}")
            self.seo_expert = None
        
        # Agent 3: SEO Exécuteur
        try:
            from seo_executor import AgentSEOExecuteur
            self.seo_executor = AgentSEOExecuteur()
            print("   ✅ Agent SEO Exécuteur chargé")
        except Exception as e:
            print(f"   ❌ Erreur Agent SEO Exécuteur: {str(e)}")
            self.seo_executor = None
        
        # Configuration
        self.sites_to_optimize = []  # Sites clients à optimiser
        self.emails_sent_today = 0
        self.max_emails_per_day = 50
        
        print("\n✅ Orchestrateur initialisé\n")
    
    def add_client_site(self, site_url: str, keywords: list):
        """Ajoute un site client à optimiser"""
        self.sites_to_optimize.append({
            'url': site_url,
            'keywords': keywords,
            'agent': self.seo_expert(site_url) if self.seo_expert else None
        })
        print(f"✅ Site ajouté: {site_url}")
    
    # ========== TÂCHES AGENT PROSPECTION ==========
    
    def task_prospection_matinale(self):
        """09h00 - Prospection d'une nouvelle ville"""
        if not self.prospector:
            return
        
        print(f"\n{'='*80}")
        print(f"🌅 [09:00] PROSPECTION MATINALE")
        print(f"{'='*80}\n")
        
        try:
            # Configuration des villes (à charger depuis config)
            cities = [
                {'city': 'Courtry', 'postal_code': '77181'},
                {'city': 'Chelles', 'postal_code': '77500'},
                {'city': 'Meaux', 'postal_code': '77100'},
            ]
            
            business_types = ["restaurant", "pizzeria", "coiffeur", 
                            "garage automobile", "boulangerie"]
            
            # Rotation quotidienne
            jour = datetime.now().day
            ville = cities[jour % len(cities)]
            
            results = self.prospector.prospect_city(
                city=ville['city'],
                postal_code=ville['postal_code'],
                business_types=business_types
            )
            
            self.reporter.run_daily_update()
            
            print(f"✅ Prospection terminée: {results['saved']} nouveaux prospects")
            self._log("PROSPECTION_MATINALE", f"{results['saved']} prospects")
            
        except Exception as e:
            print(f"❌ Erreur: {str(e)}")
            self._log("PROSPECTION_MATINALE_ERROR", str(e))
    
    def task_envoi_emails_matin(self):
        """10h30 - Envoi d'emails aux prospects"""
        if not self.prospector or not self.email_generator or not self.email_sender:
            return
        
        if self.emails_sent_today >= self.max_emails_per_day:
            return
        
        print(f"\n{'='*80}")
        print(f"📧 [10:30] ENVOI D'EMAILS - BATCH MATIN")
        print(f"{'='*80}\n")
        
        try:
            prospects = self.prospector.get_prospects_for_campaign(
                status='nouveau',
                limit=25
            )
            
            if prospects:
                prospects_with_emails = self.email_generator.batch_generate(prospects)
                
                results = self.email_sender.send_campaign(
                    prospects_with_emails,
                    delay_seconds=60,
                    dry_run=False  # 🚨 MODE RÉEL
                )
                
                self.emails_sent_today += results['sent']
                print(f"✅ {results['sent']} emails envoyés ({self.emails_sent_today}/{self.max_emails_per_day})")
                self._log("ENVOI_EMAILS_MATIN", f"{results['sent']} emails")
            else:
                print("ℹ️  Aucun nouveau prospect")
                
        except Exception as e:
            print(f"❌ Erreur: {str(e)}")
            self._log("ENVOI_EMAILS_ERROR", str(e))
    
    # ========== TÂCHES AGENTS SEO ==========
    
    def task_analyse_seo_quotidienne(self):
        """11h00 - Analyse SEO de tous les sites clients"""
        if not self.seo_expert:
            return
        
        print(f"\n{'='*80}")
        print(f"🔍 [11:00] ANALYSE SEO QUOTIDIENNE - TOUS LES SITES")
        print(f"{'='*80}\n")
        
        for i, site_data in enumerate(self.sites_to_optimize, 1):
            print(f"\n[{i}/{len(self.sites_to_optimize)}] Analyse de {site_data['url']}")
            
            try:
                if site_data['agent']:
                    results = site_data['agent'].run_daily_analysis(
                        keywords=site_data['keywords']
                    )
                    
                    print(f"   ✅ Score: {results['avg_score']}/100")
                    print(f"   💡 {results['recommendations_count']} recommandations")
                    
                    self._log("ANALYSE_SEO", f"{site_data['url']}: {results['avg_score']}/100")
                
            except Exception as e:
                print(f"   ❌ Erreur: {str(e)}")
                self._log("ANALYSE_SEO_ERROR", f"{site_data['url']}: {str(e)}")
    
    def task_execution_seo_apres_midi(self):
        """14h00 - Exécution des tâches SEO"""
        if not self.seo_executor:
            return
        
        print(f"\n{'='*80}")
        print(f"🔧 [14:00] EXÉCUTION DES TÂCHES SEO")
        print(f"{'='*80}\n")
        
        try:
            results = self.seo_executor.run_execution_cycle(max_tasks=10)
            
            if results:
                print(f"✅ {results['success']} tâches exécutées avec succès")
                self._log("EXECUTION_SEO", f"{results['success']}/{results['total_tasks']}")
            
        except Exception as e:
            print(f"❌ Erreur: {str(e)}")
            self._log("EXECUTION_SEO_ERROR", str(e))
    
    def task_envoi_emails_apres_midi(self):
        """15h00 - Second batch d'emails"""
        if not self.prospector or not self.email_generator or not self.email_sender:
            return
        
        if self.emails_sent_today >= self.max_emails_per_day:
            return
        
        print(f"\n{'='*80}")
        print(f"📧 [15:00] ENVOI D'EMAILS - BATCH APRÈS-MIDI")
        print(f"{'='*80}\n")
        
        try:
            remaining = self.max_emails_per_day - self.emails_sent_today
            prospects = self.prospector.get_prospects_for_campaign(
                status='nouveau',
                limit=min(25, remaining)
            )
            
            if prospects:
                prospects_with_emails = self.email_generator.batch_generate(prospects)
                
                results = self.email_sender.send_campaign(
                    prospects_with_emails,
                    delay_seconds=60,
                    dry_run=False  # 🚨 MODE RÉEL
                )
                
                self.emails_sent_today += results['sent']
                print(f"✅ {results['sent']} emails envoyés (Total: {self.emails_sent_today}/{self.max_emails_per_day})")
                self._log("ENVOI_EMAILS_APRES_MIDI", f"{results['sent']} emails")
            else:
                print("ℹ️  Aucun nouveau prospect")
                
        except Exception as e:
            print(f"❌ Erreur: {str(e)}")
            self._log("ENVOI_EMAILS_APRES_MIDI_ERROR", str(e))
    
    def task_rapports_fin_journee(self):
        """18h00 - Rapports de fin de journée"""
        print(f"\n{'='*80}")
        print(f"📊 [18:00] RAPPORTS DE FIN DE JOURNÉE")
        print(f"{'='*80}\n")
        
        # Rapport prospection
        if self.reporter:
            try:
                self.reporter.run_daily_update()
                print("✅ Rapport prospection généré")
            except Exception as e:
                print(f"❌ Erreur rapport prospection: {str(e)}")
        
        # Résumé de la journée
        print(f"\n📊 RÉSUMÉ DE LA JOURNÉE:")
        print(f"   📧 Emails envoyés: {self.emails_sent_today}")
        print(f"   🌐 Sites optimisés: {len(self.sites_to_optimize)}")
        print(f"   📂 Rapports disponibles:")
        print(f"      • Prospection: data/rapport_prospection.xlsx")
        print(f"      • SEO: agent_seo_expert/data/seo_tracking.db")
        
        # Réinitialise le compteur pour demain
        self.emails_sent_today = 0
        
        self._log("RAPPORTS_JOURNEE", f"Journée terminée")
    
    def _log(self, action: str, details: str):
        """Log dans le fichier"""
        os.makedirs('logs', exist_ok=True)
        with open('logs/orchestrateur.log', 'a') as f:
            f.write(f"{datetime.now().isoformat()} | {action} | {details}\n")
    
    def start_autonomous_mode(self):
        """Démarre le mode autonome complet avec les 3 agents"""
        
        print("\n" + "="*80)
        print("🚀 DÉMARRAGE DU MODE AUTONOME COMPLET")
        print("="*80)
        print("\n📅 PLANNING QUOTIDIEN:")
        print("\n🤖 AGENT PROSPECTION:")
        print("   • 09h00 - Prospection nouvelle ville")
        print("   • 10h30 - Envoi emails (batch 1)")
        print("   • 15h00 - Envoi emails (batch 2)")
        
        print("\n🔍 AGENTS SEO:")
        print("   • 11h00 - Analyse SEO tous les sites")
        print("   • 14h00 - Exécution des tâches SEO")
        
        print("\n📊 RAPPORTS:")
        print("   • 18h00 - Rapports de fin de journée")
        
        print(f"\n⚙️  PARAMÈTRES:")
        print(f"   • Max emails/jour: {self.max_emails_per_day}")
        print(f"   • Sites clients: {len(self.sites_to_optimize)}")
        
        print("\n🚨 MODE RÉEL ACTIVÉ (envois effectifs)")
        print("="*80 + "\n")
        
        # Programme les tâches
        schedule.every().day.at("09:00").do(self.task_prospection_matinale)
        schedule.every().day.at("10:30").do(self.task_envoi_emails_matin)
        schedule.every().day.at("11:00").do(self.task_analyse_seo_quotidienne)
        schedule.every().day.at("14:00").do(self.task_execution_seo_apres_midi)
        schedule.every().day.at("15:00").do(self.task_envoi_emails_apres_midi)
        schedule.every().day.at("18:00").do(self.task_rapports_fin_journee)
        
        print("⏰ Orchestrateur en attente...")
        print("   (Appuie sur Ctrl+C pour arrêter)\n")
        
        # Boucle infinie
        while True:
            schedule.run_pending()
            time.sleep(60)


def mode_demo():
    """Mode démo pour tester sans attendre les horaires"""
    orchestrateur = OrchestrateurPrincipal()
    
    # Ajoute des sites clients de test
    orchestrateur.add_client_site(
        "https://exemple-pizzeria.fr",
        ["pizza", "livraison", "napolitaine"]
    )
    
    print("\n🧪 MODE DÉMO - Exécution immédiate\n")
    
    # Exécute les tâches immédiatement
    orchestrateur.task_prospection_matinale()
    time.sleep(2)
    
    orchestrateur.task_envoi_emails_matin()
    time.sleep(2)
    
    orchestrateur.task_analyse_seo_quotidienne()
    time.sleep(2)
    
    orchestrateur.task_execution_seo_apres_midi()
    time.sleep(2)
    
    orchestrateur.task_rapports_fin_journee()
    
    print("\n✅ Démo terminée!")


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        mode_demo()
    else:
        # Mode autonome réel
        orchestrateur = OrchestrateurPrincipal()
        
        # AJOUTE ICI TES SITES CLIENTS
        # orchestrateur.add_client_site("https://mon-client.fr", ["mot-clé1", "mot-clé2"])
        
        orchestrateur.start_autonomous_mode()
