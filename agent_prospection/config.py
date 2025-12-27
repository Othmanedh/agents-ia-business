# Configuration de l'Agent IA de Prospection
# Ce fichier te permet de personnaliser facilement l'agent sans toucher au code

# ============================================================
# CONFIGURATION EMAIL (SMTP)
# ============================================================

# Pour Gmail:
# 1. Active l'authentification à 2 facteurs
# 2. Génère un mot de passe d'application: https://myaccount.google.com/apppasswords
# 3. Utilise ce mot de passe ci-dessous

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
EMAIL_ADDRESS = "ton_email@gmail.com"  # ← TON EMAIL ICI
EMAIL_PASSWORD = "xxxx xxxx xxxx xxxx"  # ← TON MOT DE PASSE APP ICI
FROM_NAME = "Othmane - Développeur Web"  # ← TON NOM

# Autres providers SMTP:
# OVH: smtp.mail.ovh.net:587
# Outlook: smtp.office365.com:587
# Yahoo: smtp.mail.yahoo.com:587

# ============================================================
# VILLES À PROSPECTER
# ============================================================

CITIES = [
    {"city": "Courtry", "postal_code": "77181"},
    {"city": "Chelles", "postal_code": "77500"},
    # Ajoute tes villes ici:
    # {"city": "Paris", "postal_code": "75001"},
    # {"city": "Lyon", "postal_code": "69001"},
]

# ============================================================
# TYPES DE COMMERCES CIBLÉS
# ============================================================

BUSINESS_TYPES = [
    "restaurant",
    "pizzeria",
    "coiffeur",
    "garage automobile",
    "boulangerie",
    "pressing",
    "institut de beauté",
    # Ajoute d'autres types:
    # "fleuriste",
    # "traiteur",
    # "agence immobilière",
]

# ============================================================
# PARAMÈTRES DE CAMPAGNE
# ============================================================

# Délai entre chaque email (en secondes)
# Recommandé: 60-120 secondes pour éviter le spam
EMAIL_DELAY = 60

# Nombre maximum d'emails par jour
# Recommandé: 50 au début, puis augmente progressivement
MAX_EMAILS_PER_DAY = 50

# ============================================================
# TARIFS (POUR LES EMAILS)
# ============================================================

# Tes tarifs pour les mentions dans les emails
PRICING = {
    "site_vitrine": "800€",
    "site_reservation": "1500€",
    "ecommerce": "2500€",
    "maintenance_months": 3,
    "payment_installments": 3
}

# ============================================================
# TES COORDONNÉES (POUR LES EMAILS)
# ============================================================

YOUR_INFO = {
    "name": "Othmane",
    "phone": "+33 X XX XX XX XX",  # ← TON TÉLÉPHONE
    "website": "https://ton-portfolio.fr",  # ← TON SITE
    "linkedin": "",  # Optionnel
}

# ============================================================
# CONFIGURATION AVANCÉE
# ============================================================

# APIs Externes (optionnelles - laisser vide si pas d'abonnement)
GOOGLE_PLACES_API_KEY = ""  # Pour recherche précise (30€/mois)
HUNTER_API_KEY = ""  # Pour vérification emails (50€/mois)
ANTHROPIC_API_KEY = ""  # Pour IA avancée (optionnel)

# Mode Debug
DEBUG = True  # True = affiche plus de logs, False = silencieux

# Base de données
DB_PATH = "data/prospects.db"

# ============================================================
# NOTES
# ============================================================

# 1. Ne partage JAMAIS ce fichier publiquement (mots de passe dedans)
# 2. Commence avec peu de villes et peu d'emails
# 3. Utilise toujours dry_run=True pour tester d'abord
# 4. Respecte le RGPD: emails B2B uniquement, lien de désinscription
