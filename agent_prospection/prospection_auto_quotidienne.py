#!/usr/bin/env python3
"""
Script d'Automatisation Quotidienne
Lance la prospection et génère les rapports automatiquement

Usage:
    python prospection_auto_quotidienne.py

Pour automatiser avec cron (Linux/Mac):
    crontab -e
    # Ajoute cette ligne pour lancer tous les jours à 9h:
    0 9 * * * cd /chemin/vers/agent_prospection && python3 prospection_auto_quotidienne.py >> logs/cron.log 2>&1

Pour automatiser avec Task Scheduler (Windows):
    - Ouvre le Planificateur de tâches
    - Crée une nouvelle tâche
    - Déclencheur: Tous les jours à 9h
    - Action: python.exe prospection_auto_quotidienne.py
"""

import sys
import os
from datetime import datetime

# Ajoute le dossier app au path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))

from prospector import ProspectingAgent
from email_generator import AIEmailGenerator
from email_sender import EmailSender
from auto_reporter import AutoReporter

# Charge la configuration
try:
    import config
    CITIES = config.CITIES
    BUSINESS_TYPES = config.BUSINESS_TYPES
except ImportError:
    # Configuration par défaut si pas de config.py
    CITIES = [
        {'city': 'Courtry', 'postal_code': '77181'},
        {'city': 'Chelles', 'postal_code': '77500'}
    ]
    BUSINESS_TYPES = [
        "restaurant", "pizzeria", "coiffeur", 
        "garage automobile", "boulangerie"
    ]


def prospection_automatique_quotidienne():
    """
    Lance la prospection quotidienne automatique
    - Prospecte 1-2 villes par jour
    - Génère les rapports
    - N'envoie PAS d'emails automatiquement (sécurité)
    """
    
    print("\n" + "="*70)
    print(f"🤖 PROSPECTION AUTOMATIQUE QUOTIDIENNE")
    print(f"📅 {datetime.now().strftime('%A %d %B %Y - %H:%M')}")
    print("="*70 + "\n")
    
    # Initialise les modules
    prospector = ProspectingAgent()
    reporter = AutoReporter()
    
    # Rotation des villes (change chaque jour)
    jour_du_mois = datetime.now().day
    ville_index = (jour_du_mois - 1) % len(CITIES)
    ville_du_jour = CITIES[ville_index]
    
    print(f"🎯 Ville du jour: {ville_du_jour['city']}")
    print(f"🏪 Types de commerces: {', '.join(BUSINESS_TYPES[:3])}")
    print()
    
    try:
        # Lance la prospection de la ville du jour
        results = prospector.prospect_city(
            city=ville_du_jour['city'],
            postal_code=ville_du_jour['postal_code'],
            business_types=BUSINESS_TYPES
        )
        
        print(f"\n✅ Prospection terminée avec succès!")
        print(f"   Nouveaux prospects: {results['saved']}")
        
        # Génère les rapports automatiques
        print("\n📊 Génération des rapports...")
        reporter.run_daily_update()
        
        # Log de succès
        with open('logs/prospection_auto.log', 'a') as f:
            f.write(f"{datetime.now().isoformat()} - SUCCESS - {ville_du_jour['city']}: {results['saved']} prospects\n")
        
        print("\n✅ Prospection automatique terminée!")
        print(f"📂 Rapport disponible: data/rapport_prospection.xlsx")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Erreur lors de la prospection: {str(e)}")
        
        # Log d'erreur
        with open('logs/prospection_auto.log', 'a') as f:
            f.write(f"{datetime.now().isoformat()} - ERROR - {str(e)}\n")
        
        return False


def rapport_uniquement():
    """
    Génère uniquement les rapports sans prospecter
    Utile si tu as déjà fait de la prospection manuellement
    """
    print("\n📊 Génération des rapports uniquement...")
    reporter = AutoReporter()
    reporter.run_daily_update()
    print("✅ Rapports mis à jour!")


def test_mode():
    """
    Mode test pour vérifier que tout fonctionne
    """
    print("\n🧪 MODE TEST\n")
    
    prospector = ProspectingAgent()
    reporter = AutoReporter()
    
    # Prospecte juste 1 ville avec 2 types
    results = prospector.prospect_city(
        city=CITIES[0]['city'],
        postal_code=CITIES[0]['postal_code'],
        business_types=BUSINESS_TYPES[:2]  # Seulement 2 types pour le test
    )
    
    # Génère le rapport
    reporter.run_daily_update()
    
    print("\n✅ Test terminé! Tout fonctionne correctement.")


if __name__ == "__main__":
    # Crée le dossier logs s'il n'existe pas
    os.makedirs('logs', exist_ok=True)
    
    # Vérifie les arguments
    if len(sys.argv) > 1:
        if sys.argv[1] == "--test":
            test_mode()
        elif sys.argv[1] == "--rapport-only":
            rapport_uniquement()
        elif sys.argv[1] == "--help":
            print(__doc__)
        else:
            print("Options disponibles:")
            print("  --test          Mode test (prospecte 1 ville)")
            print("  --rapport-only  Génère uniquement les rapports")
            print("  --help          Affiche l'aide")
    else:
        # Mode normal: prospection complète
        prospection_automatique_quotidienne()
