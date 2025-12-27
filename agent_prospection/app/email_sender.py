"""
Module d'Envoi d'Emails
Gère l'envoi automatique des emails de prospection
"""

import smtplib
import sqlite3
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from typing import Dict, List
import time
import json

class EmailSender:
    """Gère l'envoi des emails de prospection"""
    
    def __init__(self, db_path: str = "data/prospects.db"):
        self.db_path = db_path
        self.smtp_config = self.load_smtp_config()
    
    def load_smtp_config(self) -> Dict:
        """
        Charge la configuration SMTP
        À personnaliser avec tes identifiants
        """
        return {
            'smtp_server': 'smtp.gmail.com',  # Ou ton serveur SMTP
            'smtp_port': 587,
            'email': 'ton_email@gmail.com',  # TON EMAIL
            'password': 'ton_mot_de_passe_app',  # MOT DE PASSE APP GMAIL
            'from_name': 'Othmane - Développeur Web'
        }
    
    def configure_smtp(self, smtp_server: str, smtp_port: int, 
                       email: str, password: str, from_name: str = None):
        """Configure les paramètres SMTP"""
        self.smtp_config = {
            'smtp_server': smtp_server,
            'smtp_port': smtp_port,
            'email': email,
            'password': password,
            'from_name': from_name or email
        }
        print("✅ Configuration SMTP mise à jour")
    
    def send_email(self, to_email: str, subject: str, message: str, 
                   prospect_id: int = None, dry_run: bool = True) -> bool:
        """
        Envoie un email
        dry_run=True pour tester sans envoyer
        """
        
        if dry_run:
            print(f"   🧪 [DRY RUN] Email vers {to_email}")
            print(f"      Sujet: {subject}")
            return True
        
        try:
            # Crée le message
            msg = MIMEMultipart('alternative')
            msg['From'] = f"{self.smtp_config['from_name']} <{self.smtp_config['email']}>"
            msg['To'] = to_email
            msg['Subject'] = subject
            
            # Ajoute le corps du message
            msg.attach(MIMEText(message, 'plain', 'utf-8'))
            
            # Connexion au serveur SMTP
            with smtplib.SMTP(self.smtp_config['smtp_server'], 
                            self.smtp_config['smtp_port']) as server:
                server.starttls()
                server.login(self.smtp_config['email'], self.smtp_config['password'])
                server.send_message(msg)
            
            # Enregistre dans la base
            if prospect_id:
                self.log_email_sent(prospect_id, subject, message)
            
            print(f"   ✅ Email envoyé à {to_email}")
            return True
            
        except Exception as e:
            print(f"   ❌ Erreur envoi vers {to_email}: {str(e)}")
            return False
    
    def log_email_sent(self, prospect_id: int, subject: str, message: str):
        """Enregistre l'envoi d'un email dans la base"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO email_campaigns (prospect_id, subject, message, sent_at)
            VALUES (?, ?, ?, ?)
        """, (prospect_id, subject, message, datetime.now()))
        
        # Met à jour le statut du prospect
        cursor.execute("""
            UPDATE prospects 
            SET status = 'contacté', updated_at = ?
            WHERE id = ?
        """, (datetime.now(), prospect_id))
        
        conn.commit()
        conn.close()
    
    def send_campaign(self, prospects_with_emails: List[Dict], 
                     delay_seconds: int = 60, dry_run: bool = True) -> Dict:
        """
        Lance une campagne d'emails
        delay_seconds: délai entre chaque email pour éviter le spam
        """
        
        print(f"\n{'='*60}")
        print(f"📨 LANCEMENT DE LA CAMPAGNE EMAIL")
        print(f"{'='*60}")
        print(f"Nombre d'emails: {len(prospects_with_emails)}")
        print(f"Délai entre envois: {delay_seconds}s")
        print(f"Mode: {'TEST (DRY RUN)' if dry_run else 'PRODUCTION'}")
        print(f"{'='*60}\n")
        
        results = {
            'total': len(prospects_with_emails),
            'sent': 0,
            'failed': 0,
            'skipped': 0
        }
        
        for i, item in enumerate(prospects_with_emails, 1):
            prospect = item['prospect']
            email_data = item['email']
            
            print(f"[{i}/{results['total']}] 📧 {prospect['business_name']}")
            print(f"   Email: {prospect['email']}")
            
            # Vérifie qu'il y a un email
            if not prospect.get('email'):
                print(f"   ⚠️  Pas d'email - ignoré")
                results['skipped'] += 1
                continue
            
            # Envoie l'email
            success = self.send_email(
                to_email=prospect['email'],
                subject=email_data['subject'],
                message=email_data['message'],
                prospect_id=prospect.get('id'),
                dry_run=dry_run
            )
            
            if success:
                results['sent'] += 1
            else:
                results['failed'] += 1
            
            # Délai entre les envois (sauf pour le dernier)
            if i < results['total'] and not dry_run:
                print(f"   ⏳ Pause de {delay_seconds}s...")
                time.sleep(delay_seconds)
        
        # Résumé
        print(f"\n{'='*60}")
        print(f"📊 RÉSUMÉ DE LA CAMPAGNE")
        print(f"{'='*60}")
        print(f"✅ Envoyés: {results['sent']}")
        print(f"❌ Échecs: {results['failed']}")
        print(f"⚠️  Ignorés: {results['skipped']}")
        print(f"{'='*60}\n")
        
        return results
    
    def get_campaign_stats(self) -> Dict:
        """Récupère les statistiques des campagnes"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Total envoyés
        cursor.execute("SELECT COUNT(*) FROM email_campaigns")
        total_sent = cursor.fetchone()[0]
        
        # Taux de réponse
        cursor.execute("SELECT COUNT(*) FROM email_campaigns WHERE replied = 1")
        total_replied = cursor.fetchone()[0]
        
        # Par statut
        cursor.execute("""
            SELECT status, COUNT(*) 
            FROM prospects 
            GROUP BY status
        """)
        status_breakdown = dict(cursor.fetchall())
        
        conn.close()
        
        return {
            'total_sent': total_sent,
            'total_replied': total_replied,
            'reply_rate': f"{(total_replied/total_sent*100):.1f}%" if total_sent > 0 else "0%",
            'status_breakdown': status_breakdown
        }
    
    def test_smtp_connection(self) -> bool:
        """Test la connexion SMTP"""
        try:
            print("🔌 Test de connexion SMTP...")
            with smtplib.SMTP(self.smtp_config['smtp_server'], 
                            self.smtp_config['smtp_port'], timeout=10) as server:
                server.starttls()
                server.login(self.smtp_config['email'], self.smtp_config['password'])
            
            print("✅ Connexion SMTP réussie!")
            return True
            
        except Exception as e:
            print(f"❌ Erreur de connexion SMTP: {str(e)}")
            print("\n💡 Vérifiez:")
            print("   - Serveur SMTP et port corrects")
            print("   - Email et mot de passe valides")
            print("   - Pour Gmail: activer 'Mots de passe d'application'")
            return False


if __name__ == "__main__":
    # Test du sender
    sender = EmailSender()
    
    # Test avec un prospect fictif
    test_campaign = [{
        'prospect': {
            'id': 1,
            'business_name': 'Test Restaurant',
            'email': 'test@example.com'
        },
        'email': {
            'subject': 'Test - Site web professionnel',
            'message': 'Ceci est un test...'
        }
    }]
    
    # Lance en mode dry_run (ne envoie pas vraiment)
    sender.send_campaign(test_campaign, delay_seconds=5, dry_run=True)
