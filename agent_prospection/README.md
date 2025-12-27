# 🤖 Agent IA de Prospection Automatique

Un système complet d'automatisation de la prospection pour trouver et contacter automatiquement des commerces locaux.

## 📋 Table des matières
- [Fonctionnalités](#fonctionnalités)
- [Installation](#installation)
- [Configuration](#configuration)
- [Utilisation](#utilisation)
- [Architecture](#architecture)
- [Roadmap](#roadmap)

---

## ✨ Fonctionnalités

### ✅ Version Actuelle (Gratuite)

- **🔍 Prospection Automatique**
  - Recherche de commerces ville par ville
  - Extraction d'emails depuis les sites web
  - Génération d'emails probables
  - Base de données SQLite pour stockage

- **✍️ Génération d'Emails IA**
  - Messages personnalisés par type de commerce
  - Templates intelligents (restaurant, pizzeria, coiffeur, etc.)
  - Personnalisation automatique

- **📧 Envoi d'Emails**
  - Système d'envoi SMTP (Gmail, etc.)
  - Mode test (dry_run) pour vérifier avant envoi
  - Délai automatique entre envois
  - Tracking des campagnes

- **📊 Dashboard Web**
  - Interface graphique moderne
  - Statistiques en temps réel
  - Gestion des prospects
  - Lancement de campagnes

### 🚀 Fonctionnalités Futures

- **Intégration Google Places API** (30€/mois)
  - Recherche précise et exhaustive
  - Coordonnées complètes des commerces
  
- **Enrichissement d'emails** (50-100€/mois)
  - Hunter.io / Dropcontact
  - Taux de succès de 70-80%
  
- **IA Avancée** (optionnel)
  - Claude API pour emails ultra-personnalisés
  - Génération de suivi intelligent

---

## 🚀 Installation

### Prérequis
- Python 3.8+
- pip

### Étape 1: Clone ou télécharge le projet
```bash
cd agent_prospection
```

### Étape 2: Installe les dépendances
```bash
pip install -r requirements.txt
```

### Étape 3: Structure créée automatiquement
```
agent_prospection/
├── app/
│   ├── prospector.py          # Module de prospection
│   ├── email_generator.py     # Générateur d'emails IA
│   └── email_sender.py        # Envoi d'emails
├── data/                      # Base de données (créée auto)
├── templates/                 # Templates HTML
├── logs/                      # Logs
├── main.py                    # Script principal
├── dashboard.py               # Interface web
└── requirements.txt
```

---

## ⚙️ Configuration

### 1. Configuration SMTP (pour envoi d'emails)

**Option 1: Gmail (recommandé pour commencer)**

1. Active l'authentification à 2 facteurs sur ton compte Google
2. Génère un "Mot de passe d'application":
   - Va sur https://myaccount.google.com/security
   - Clique sur "Mots de passe d'application"
   - Génère un mot de passe pour "Mail"
   
3. Modifie `app/email_sender.py`:
```python
self.smtp_config = {
    'smtp_server': 'smtp.gmail.com',
    'smtp_port': 587,
    'email': 'ton_email@gmail.com',
    'password': 'ton_mot_de_passe_app',  # Le mot de passe d'application
    'from_name': 'Othmane - Développeur Web'
}
```

**Option 2: Autres providers**
- **OVH**: smtp.mail.ovh.net:587
- **Outlook**: smtp.office365.com:587
- **Yahoo**: smtp.mail.yahoo.com:587

### 2. Personnalise les types de commerces

Dans `main.py`, modifie la liste:
```python
target_businesses = [
    "restaurant",
    "pizzeria", 
    "coiffeur",
    "garage automobile",
    # Ajoute les tiens...
]
```

### 3. Ajoute tes villes cibles

Dans `main.py`:
```python
cities_to_prospect = [
    {'city': 'Courtry', 'postal_code': '77181'},
    {'city': 'Chelles', 'postal_code': '77500'},
    # Ajoute d'autres villes...
]
```

---

## 💻 Utilisation

### Mode 1: Script Python (Terminal)

**Prospection + Génération d'emails (sans envoi)**
```bash
python main.py
```

Cela va:
1. Prospecter toutes les villes configurées
2. Trouver/générer les emails
3. Sauvegarder dans la base de données
4. Afficher le dashboard texte

**Aperçu du résultat:**
```
🔍 Recherche des commerces à Courtry (77181)...
   → Recherche: restaurant
   → Recherche: pizzeria
✅ 6 commerces trouvés

[1/6] 🏪 Pizza Bella
   🔮 Email probable: contact@pizzabella.fr
   💾 Sauvegardé

📊 RÉSUMÉ
🏪 Commerces trouvés: 6
✅ Emails réels: 2
🔮 Emails probables: 4
```

### Mode 2: Dashboard Web (Interface Graphique)

**Lance le dashboard:**
```bash
python dashboard.py
```

**Ouvre dans ton navigateur:**
```
http://localhost:5000
```

**Fonctionnalités du Dashboard:**
- 📊 Statistiques en temps réel
- 🔍 Lancer des prospections
- ✍️ Générer les emails
- 📧 Envoyer les campagnes (mode test ou réel)
- 📋 Voir la liste des prospects

---

## 🎯 Workflow Recommandé

### Phase 1: Test Initial (Gratuit)
1. Configure SMTP avec ton email
2. Prospecte 1-2 villes pour tester
3. Génère les emails
4. **Envoie en mode TEST** (`dry_run=True`)
5. Vérifie la qualité des emails générés

### Phase 2: Première Vraie Campagne
1. Choisis 3-5 villes
2. Prospecte tous les types de commerces
3. Vérifie les emails trouvés/générés
4. **Envoie à 10-20 prospects** en mode réel
5. Analyse les réponses

### Phase 3: Scale Up (Investissement)
Si tu obtiens des résultats:
1. Investis dans Google Places API (30€/mois)
   - Meilleure recherche de commerces
2. Ajoute Hunter.io (50€/mois)
   - Emails vérifiés à 70-80%
3. Prospecte 10-20 villes par mois
4. Automatise avec cron jobs

---

## 📁 Structure de la Base de Données

### Table `prospects`
```sql
- id (auto)
- business_name (ex: "Pizza Bella")
- business_type (ex: "pizzeria")
- address
- city
- postal_code
- phone
- website
- email
- email_confidence (high/medium/low)
- status (nouveau/contacté/intéressé/refus)
- notes
- created_at
- updated_at
```

### Table `email_campaigns`
```sql
- id
- prospect_id
- subject
- message
- sent_at
- opened (bool)
- clicked (bool)
- replied (bool)
```

---

## 🔧 Commandes Utiles

### Voir les prospects dans la base
```bash
python
>>> import sqlite3
>>> conn = sqlite3.connect('data/prospects.db')
>>> cursor = conn.cursor()
>>> cursor.execute("SELECT business_name, email, status FROM prospects LIMIT 10")
>>> for row in cursor.fetchall():
...     print(row)
```

### Réinitialiser tous les statuts à "nouveau"
```bash
python
>>> import sqlite3
>>> conn = sqlite3.connect('data/prospects.db')
>>> cursor = conn.cursor()
>>> cursor.execute("UPDATE prospects SET status = 'nouveau'")
>>> conn.commit()
```

### Exporter les prospects en CSV
```bash
python
>>> import sqlite3
>>> import csv
>>> conn = sqlite3.connect('data/prospects.db')
>>> cursor = conn.cursor()
>>> cursor.execute("SELECT * FROM prospects")
>>> with open('prospects.csv', 'w', newline='') as f:
...     writer = csv.writer(f)
...     writer.writerow([d[0] for d in cursor.description])
...     writer.writerows(cursor.fetchall())
```

---

## 🎨 Personnalisation des Templates

Les templates d'emails sont dans `app/email_generator.py`.

**Structure d'un template:**
```python
'pizzeria': {
    'pain_points': [
        "dépendance aux plateformes de livraison",
        "commissions élevées de 30%"
    ],
    'benefits': [
        "système de commande en ligne direct",
        "augmentez vos marges de 30%"
    ]
}
```

**Pour ajouter un nouveau type:**
1. Ouvre `app/email_generator.py`
2. Ajoute ton template dans `self.templates`
3. Définis les pain points et bénéfices

---

## 🚨 Bonnes Pratiques

### ⚠️ Respect du RGPD
- N'envoie QUE des emails B2B (commerce à commerce)
- Inclus toujours un lien de désinscription
- Respecte les demandes de retrait

### 📧 Éviter le Spam
- **Ne envoie JAMAIS plus de 50 emails/jour** au début
- Laisse **minimum 60 secondes** entre chaque email
- Utilise un email professionnel (pas @gmail.com)
- Vérifie ton SPF/DKIM/DMARC

### ✅ Maximiser les Conversions
- Personnalise le premier paragraphe
- Garde les emails courts (150 mots max)
- Un seul CTA clair
- Propose un échange court (15 min)
- Relance max 2 fois

---

## 📈 Roadmap & Améliorations Futures

### Court Terme (Gratuit)
- [ ] Ajouter un système de relance automatique
- [ ] Exporter les résultats en Excel
- [ ] Améliorer les templates par secteur

### Moyen Terme (Investissement léger)
- [ ] Intégrer Google Places API
- [ ] Ajouter Hunter.io pour vérification emails
- [ ] Créer des templates HTML pour les emails

### Long Terme (Scale)
- [ ] Intégration CRM (HubSpot, Pipedrive)
- [ ] Suivi des ouvertures/clics
- [ ] A/B testing automatique
- [ ] Webhooks pour notifications Slack

---

## 💡 Conseils de Othmane

**Pour démarrer:**
1. Commence par TA ville (tu connais le marché)
2. Teste sur 10-20 prospects max
3. Peaufine ton message selon les réponses
4. Scale progressivement

**Tarifs suggérés dans tes emails:**
- Site vitrine: 800-1200€
- Site avec système de réservation: 1500-2000€
- E-commerce simple: 2500-3500€

**Closing:**
- Propose toujours un paiement en 3x
- Offre 3 mois de maintenance gratuite
- Montre 2-3 exemples concrets

---

## 🤝 Support

**Problèmes courants:**

1. **Erreur SMTP**
   - Vérifie ton mot de passe d'application
   - Teste la connexion avec `test_smtp_connection()`

2. **Pas d'emails trouvés**
   - Normal: ~60% des commerces n'ont pas de site
   - Les emails probables fonctionnent à ~30%

3. **Base de données verrouillée**
   - Ferme tous les scripts Python
   - Redémarre

---

## 📝 Licence

Ce projet est à usage personnel. Ne revends pas le code tel quel.

---

## 🎉 Version

**v1.0.0** - Version initiale gratuite
- Prospection automatique
- Génération d'emails IA
- Dashboard web
- Base de données locale

---

**Créé avec ❤️ pour automatiser ta prospection**

*N'hésite pas à personnaliser ce README selon tes besoins !*
