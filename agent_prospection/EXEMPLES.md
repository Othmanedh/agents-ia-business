# 📚 Exemples d'Utilisation - Agent IA de Prospection

## 🎯 Scénario 1: Première Prospection Complète

**Objectif:** Prospecter 3 villes et envoyer des emails

```python
from main import ProspectionOrchestrator

# Initialise l'orchestrateur
orchestrator = ProspectionOrchestrator()

# Configure les villes
cities = [
    {'city': 'Courtry', 'postal_code': '77181'},
    {'city': 'Chelles', 'postal_code': '77500'},
    {'city': 'Noisiel', 'postal_code': '77186'}
]

# Configure les types de commerces
business_types = [
    "restaurant", "pizzeria", "coiffeur"
]

# Lance la prospection (sans envoi)
results = orchestrator.run_full_prospection(
    cities=cities,
    business_types=business_types,
    send_emails=False
)

# Affiche les stats
orchestrator.print_dashboard()
```

---

## 📧 Scénario 2: Envoi d'une Campagne Test

**Objectif:** Envoyer 10 emails en mode test

```python
from main import ProspectionOrchestrator

orchestrator = ProspectionOrchestrator()

# Configure SMTP d'abord dans app/email_sender.py

# Envoie aux 10 premiers prospects en mode TEST
results = orchestrator.send_prepared_campaign(dry_run=True)

print(f"Emails testés: {results['sent']}")
```

---

## 🎯 Scénario 3: Prospection Ciblée Pizzerias

**Objectif:** Trouver uniquement les pizzerias dans ta région

```python
from app.prospector import ProspectingAgent

agent = ProspectingAgent()

# Villes de Seine-et-Marne
cities = [
    {'city': 'Meaux', 'postal_code': '77100'},
    {'city': 'Melun', 'postal_code': '77000'},
    {'city': 'Chelles', 'postal_code': '77500'},
    {'city': 'Pontault-Combault', 'postal_code': '77340'}
]

# Uniquement pizzerias
for city_info in cities:
    agent.prospect_city(
        city=city_info['city'],
        postal_code=city_info['postal_code'],
        business_types=['pizzeria']
    )
```

---

## 📊 Scénario 4: Export et Analyse

**Objectif:** Exporter les prospects pour analyse

```python
from app.exporter import ProspectExporter

exporter = ProspectExporter()

# Export tous les prospects en CSV
exporter.export_to_csv("mes_prospects.csv")

# Export uniquement ceux contactés
exporter.export_to_csv("contactes.csv", status="contacté")

# Export pour faire des appels
exporter.export_for_cold_calling("liste_appels.csv")

# Rapport hebdomadaire
exporter.print_weekly_report()
```

---

## ✍️ Scénario 5: Personnaliser un Email Avant Envoi

**Objectif:** Modifier un email généré pour un prospect spécifique

```python
from app.prospector import ProspectingAgent
from app.email_generator import AIEmailGenerator

agent = ProspectingAgent()
generator = AIEmailGenerator()

# Récupère UN prospect
prospects = agent.get_prospects_for_campaign(status='nouveau', limit=1)
prospect = prospects[0]

# Génère l'email
email = generator.generate_email_simple(prospect)

# Affiche pour voir
generator.preview_email(email)

# Modifie le message si tu veux
email['message'] = email['message'].replace(
    "800€", "699€"  # Exemple: change le prix
)

# Maintenant tu peux l'envoyer manuellement
from app.email_sender import EmailSender
sender = EmailSender()

sender.send_email(
    to_email=prospect['email'],
    subject=email['subject'],
    message=email['message'],
    prospect_id=prospect['id'],
    dry_run=False  # Envoi réel
)
```

---

## 🔄 Scénario 6: Relance Automatique

**Objectif:** Relancer les prospects qui n'ont pas répondu

```python
from app.prospector import ProspectingAgent
from app.email_generator import AIEmailGenerator
from app.email_sender import EmailSender
import sqlite3
from datetime import datetime, timedelta

agent = ProspectingAgent()
generator = AIEmailGenerator()
sender = EmailSender()

# Trouve les prospects contactés il y a 3-7 jours sans réponse
conn = sqlite3.connect(agent.db_path)
cursor = conn.cursor()

cursor.execute("""
    SELECT DISTINCT p.* 
    FROM prospects p
    JOIN email_campaigns ec ON p.id = ec.prospect_id
    WHERE ec.sent_at BETWEEN datetime('now', '-7 days') AND datetime('now', '-3 days')
    AND ec.replied = 0
    AND p.status = 'contacté'
""")

prospects_to_follow_up = cursor.fetchall()
conn.close()

print(f"📧 {len(prospects_to_follow_up)} prospects à relancer")

# Génère et envoie les relances
for prospect in prospects_to_follow_up:
    # Génère email de relance
    followup = generator.generate_follow_up(
        prospect=dict(prospect),
        attempt_number=2
    )
    
    # Envoie
    sender.send_email(
        to_email=prospect['email'],
        subject=followup['subject'],
        message=followup['message'],
        prospect_id=prospect['id'],
        dry_run=True  # Mode test
    )
```

---

## 🎨 Scénario 7: Créer un Nouveau Template

**Objectif:** Ajouter un template pour "agence immobilière"

**Dans `app/email_generator.py`, ajoute:**

```python
'agence immobilière': {
    'pain_points': [
        "difficile de se démarquer en ligne",
        "concurrence forte avec les grandes enseignes",
        "manque de visibilité locale"
    ],
    'benefits': [
        "site web moderne qui inspire confiance",
        "intégration de vos annonces",
        "formulaire de contact qualifié",
        "référencement local optimisé"
    ]
}
```

---

## 🚀 Scénario 8: Automatisation Quotidienne

**Objectif:** Scripter une prospection quotidienne automatique

**Crée `prospection_auto.py`:**

```python
#!/usr/bin/env python3
"""
Script de prospection automatique quotidienne
À lancer avec cron: 0 9 * * * /usr/bin/python3 prospection_auto.py
"""

from main import ProspectionOrchestrator
from datetime import datetime

def prospection_quotidienne():
    orchestrator = ProspectionOrchestrator()
    
    # Villes à prospecter (tourne sur différentes villes)
    villes_rotation = [
        [{'city': 'Meaux', 'postal_code': '77100'}],
        [{'city': 'Melun', 'postal_code': '77000'}],
        [{'city': 'Fontainebleau', 'postal_code': '77300'}],
        [{'city': 'Provins', 'postal_code': '77160'}],
        [{'city': 'Torcy', 'postal_code': '77200'}]
    ]
    
    # Choisis la ville du jour (rotation sur 5 jours)
    jour = datetime.now().day % 5
    villes_du_jour = villes_rotation[jour]
    
    # Prospecte
    results = orchestrator.run_full_prospection(
        cities=villes_du_jour,
        business_types=["restaurant", "pizzeria", "coiffeur"],
        send_emails=False
    )
    
    print(f"✅ Prospection quotidienne terminée: {results}")

if __name__ == "__main__":
    prospection_quotidienne()
```

---

## 📈 Scénario 9: Dashboard Analytics Avancé

**Objectif:** Analyser les performances

```python
from app.prospector import ProspectingAgent
import sqlite3

agent = ProspectingAgent()
conn = sqlite3.connect(agent.db_path)
cursor = conn.cursor()

# Taux de conversion par type de commerce
cursor.execute("""
    SELECT 
        p.business_type,
        COUNT(DISTINCT p.id) as total,
        SUM(CASE WHEN ec.replied = 1 THEN 1 ELSE 0 END) as replied,
        ROUND(100.0 * SUM(CASE WHEN ec.replied = 1 THEN 1 ELSE 0 END) / COUNT(DISTINCT p.id), 2) as conversion_rate
    FROM prospects p
    LEFT JOIN email_campaigns ec ON p.id = ec.prospect_id
    GROUP BY p.business_type
    HAVING total > 0
    ORDER BY conversion_rate DESC
""")

print("\n📊 TAUX DE CONVERSION PAR TYPE:")
print("-" * 60)
for row in cursor.fetchall():
    biz_type, total, replied, rate = row
    print(f"{biz_type:20} | Total: {total:3} | Réponses: {replied:2} | Taux: {rate}%")

# Meilleur jour de la semaine pour envoyer
cursor.execute("""
    SELECT 
        strftime('%w', sent_at) as day_of_week,
        COUNT(*) as sent,
        SUM(replied) as replied,
        ROUND(100.0 * SUM(replied) / COUNT(*), 2) as rate
    FROM email_campaigns
    WHERE sent_at IS NOT NULL
    GROUP BY day_of_week
    ORDER BY rate DESC
""")

print("\n📅 MEILLEURS JOURS DE LA SEMAINE:")
print("-" * 60)
jours = ['Dim', 'Lun', 'Mar', 'Mer', 'Jeu', 'Ven', 'Sam']
for row in cursor.fetchall():
    day, sent, replied, rate = row
    print(f"{jours[int(day)]} | Envoyés: {sent:3} | Réponses: {replied:2} | Taux: {rate}%")

conn.close()
```

---

## 💡 Scénario 10: Script de Nettoyage

**Objectif:** Nettoyer la base de prospects invalides

```python
from app.prospector import ProspectingAgent
import sqlite3

agent = ProspectingAgent()
conn = sqlite3.connect(agent.db_path)
cursor = conn.cursor()

# Supprime les prospects sans email
cursor.execute("DELETE FROM prospects WHERE email IS NULL OR email = ''")
deleted = cursor.rowcount
print(f"🗑️  {deleted} prospects sans email supprimés")

# Supprime les doublons (même email)
cursor.execute("""
    DELETE FROM prospects
    WHERE id NOT IN (
        SELECT MIN(id)
        FROM prospects
        GROUP BY email
    )
""")
deleted = cursor.rowcount
print(f"🗑️  {deleted} doublons supprimés")

# Marque comme "ignoré" les prospects refusés
cursor.execute("""
    UPDATE prospects 
    SET status = 'ignoré'
    WHERE id IN (
        SELECT prospect_id 
        FROM email_campaigns 
        WHERE message LIKE '%désabonner%' OR message LIKE '%ne pas recontacter%'
    )
""")

conn.commit()
conn.close()
print("✅ Nettoyage terminé")
```

---

## 🎓 Conseils d'Utilisation

### Pour Débuter:
1. Commence avec **Scénario 1** (prospection simple)
2. Puis **Scénario 4** (export pour vérifier les données)
3. Ensuite **Scénario 2** (test d'envoi)

### Pour Optimiser:
1. Utilise **Scénario 9** pour analyser tes performances
2. Personnalise avec **Scénario 5**
3. Crée tes propres templates (**Scénario 7**)

### Pour Automatiser:
1. Configure **Scénario 8** avec cron
2. Mets en place **Scénario 6** pour les relances
3. Nettoie régulièrement avec **Scénario 10**

---

**💪 Tu es prêt à prospecter efficacement !**
