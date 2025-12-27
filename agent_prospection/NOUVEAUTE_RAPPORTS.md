# 🎉 NOUVEAUTÉ: Système de Rapports Automatiques

## ✨ Ce qui a été ajouté

### 📊 Fichier Excel Unique et Automatique

**Fichier:** `data/rapport_prospection.xlsx`

Un seul fichier Excel qui se met à jour automatiquement avec **toute** ta prospection :

✅ **Liste complète des prospects** organisée par département et ville
✅ **Rapport quotidien** généré tous les jours
✅ **Rapport hebdomadaire** généré chaque dimanche
✅ **Rapport mensuel** généré en fin de mois
✅ **Dashboard global** avec toutes les métriques

---

## 🆕 Nouveaux Fichiers

### Code
- `app/auto_reporter.py` - Module de reporting automatique
- `prospection_auto_quotidienne.py` - Script d'automatisation

### Documentation
- `RAPPORTS_AUTOMATIQUES.md` - Documentation complète
- `RAPPORTS_GUIDE_RAPIDE.md` - Guide de démarrage rapide

### Mise à Jour
- `requirements.txt` - Ajout d'openpyxl pour Excel
- `main.py` - Intégration du reporting automatique
- `INDEX.md` - Ajout de la nouvelle fonctionnalité

---

## 📁 Structure du Fichier Excel

### 5 Feuilles Automatiques

**1. Prospects** - Tous tes prospects triés par :
   - Département (77, 93, etc.)
   - Ville
   - Date de prospection
   
   Colonnes : Département | Ville | Code Postal | Nom Commerce | Type | Adresse | Téléphone | Email | Site Web | Confiance | Statut | Date | Notes

**2. Rapports Quotidiens** - Une ligne par jour
   - Nouveaux prospects
   - Emails trouvés/générés
   - Emails envoyés
   - Réponses reçues
   - Villes prospectées

**3. Rapports Hebdomadaires** - Bilan chaque dimanche
   - Total prospects de la semaine
   - Taux de réponse
   - Top 3 villes
   - Clients signés
   - Revenus

**4. Rapports Mensuels** - Bilan fin de mois
   - Performance globale
   - Départements couverts
   - Villes prospectées
   - Meilleur type de commerce
   - ROI

**5. Dashboard** - Vue d'ensemble
   - Total prospects
   - Total emails envoyés
   - Taux de réponse moyen
   - Métriques globales

---

## 🚀 Comment l'Utiliser

### Méthode 1: Automatique après Prospection

```bash
python main.py
```

À la fin de ta prospection, tu verras :
```
📊 Génération du rapport quotidien automatique...
✅ Données prospects mises à jour: 45 prospects
📊 RAPPORT QUOTIDIEN - 23/12/2024
...
✅ Mise à jour terminée!
📂 Fichier: data/rapport_prospection.xlsx
```

### Méthode 2: Prospection Automatique Quotidienne

```bash
python prospection_auto_quotidienne.py
```

Ce script :
- Prospecte automatiquement 1 ville différente chaque jour
- Génère le rapport quotidien
- Si dimanche → rapport hebdomadaire
- Si fin de mois → rapport mensuel
- Écrit un log dans `logs/prospection_auto.log`

### Méthode 3: Rapport Sans Prospecter

Si tu as prospecté manuellement :

```bash
python prospection_auto_quotidienne.py --rapport-only
```

---

## 🤖 Automatisation Complète

### Linux/Mac avec Cron

Pour lancer automatiquement tous les jours à 9h :

```bash
crontab -e

# Ajoute cette ligne
0 9 * * * cd /chemin/vers/agent_prospection && python3 prospection_auto_quotidienne.py >> logs/cron.log 2>&1
```

### Windows avec Task Scheduler

1. Ouvre le Planificateur de tâches
2. Créer une tâche de base
3. Nom: "Prospection Automatique"
4. Déclencheur: Quotidien à 9h
5. Action: Démarrer `python.exe prospection_auto_quotidienne.py`

---

## 💡 Avantages

### ✅ Un Seul Fichier
Plus besoin de chercher dans 20 fichiers CSV différents. Tout est dans `rapport_prospection.xlsx`.

### ✅ Mise à Jour Continue
Le fichier se nourrit automatiquement. Pas de copier/coller manuel.

### ✅ Organisation par Département
Facile de voir tous tes prospects du 77, du 93, etc.

### ✅ Suivi Temporel
Rapport quotidien → hebdomadaire → mensuel pour voir l'évolution.

### ✅ Prêt pour Excel/Sheets
Compatible Excel, LibreOffice, Google Sheets. Ouvre et consulte directement.

---

## 📊 Exemple de Vue

**Feuille "Prospects":**
```
Département | Ville     | Nom Commerce      | Type       | Email                    | Statut
77          | Courtry   | Pizza Bella       | pizzeria   | contact@pizzabella.fr   | nouveau
77          | Courtry   | Coiffeur Style    | coiffeur   | info@coiffeurstyle.fr   | contacté
77          | Chelles   | Restaurant Le Bon | restaurant | lebonplat@gmail.com     | intéressé
```

**Feuille "Rapports Quotidiens":**
```
Date       | Nouveaux | Emails Trouvés | Envoyés | Réponses | Villes
23/12/2024 | 15       | 5              | 12      | 2        | Courtry, Chelles
22/12/2024 | 22       | 8              | 18      | 3        | Meaux
```

---

## 🎯 Cas d'Usage

### 1. Bilan Quotidien (5 min)
- Ouvre le fichier Excel
- Feuille "Rapports Quotidiens"
- Dernière ligne = aujourd'hui

### 2. Préparer des Appels
- Feuille "Prospects"
- Filtre "Statut" = "nouveau"
- Filtre "Téléphone" ≠ vide
- Tri par "Ville"
- Appelle !

### 3. Réunion Hebdo
- Feuille "Rapports Hebdomadaires"
- Ligne du dimanche dernier
- Tu as tous les chiffres

### 4. Bilan Mensuel Client
- Feuille "Rapports Mensuels"
- Export en PDF
- Envoie à ton client/associé

---

## 📚 Documentation

### Pour Démarrer
→ **RAPPORTS_GUIDE_RAPIDE.md** (2 minutes de lecture)

### Documentation Complète
→ **RAPPORTS_AUTOMATIQUES.md** (tout savoir sur le système)

### Intégration
→ Voir **INDEX.md** section "Rapports Automatiques"

---

## 🔧 Personnalisation

### Ajouter des Colonnes

Édite `app/auto_reporter.py` ligne ~80 pour ajouter tes propres colonnes.

### Changer les Horaires d'Automatisation

Modifie la ligne cron ou la tâche Windows selon tes besoins.

### Modifier les Villes Prospectées

Édite `config.py` → section `CITIES` pour définir la rotation.

---

## 🎉 Résumé

**Avant:** 
- Prospecte → Copie/colle manuellement dans Excel
- Plusieurs fichiers CSV désorganisés
- Pas de suivi temporel

**Maintenant:**
- Prospecte → Rapport généré automatiquement
- Un seul fichier organisé par département/ville
- Rapports quotidiens/hebdo/mensuels automatiques
- Prêt pour cron/Task Scheduler

---

## 🚀 Prochaine Étape

1. Lance une prospection :
   ```bash
   python main.py
   ```

2. Ouvre le fichier généré :
   ```bash
   data/rapport_prospection.xlsx
   ```

3. Explore les 5 feuilles !

4. Lis la doc complète :
   ```bash
   RAPPORTS_AUTOMATIQUES.md
   ```

---

**💪 Tu as maintenant un système de reporting professionnel et automatique !**

*Mise à jour: Décembre 2025*
