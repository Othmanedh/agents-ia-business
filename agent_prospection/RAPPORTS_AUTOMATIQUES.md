# 📊 Système de Rapports Automatiques

## 🎯 Vue d'Ensemble

Le système génère **automatiquement** un fichier Excel unique qui se met à jour en continu avec :
- ✅ Liste complète des prospects par département/ville
- ✅ Rapport quotidien (tous les jours)
- ✅ Rapport hebdomadaire (tous les dimanches)
- ✅ Rapport mensuel (fin de chaque mois)
- ✅ Dashboard global avec KPIs

**Fichier unique** : `data/rapport_prospection.xlsx`

---

## 📁 Structure du Fichier Excel

### Feuille 1: "Prospects" 
**Liste complète organisée par département et ville**

| Colonne | Description |
|---------|-------------|
| Département | 2 premiers chiffres du code postal (ex: 77) |
| Ville | Nom de la ville |
| Code Postal | Code postal complet |
| Nom du Commerce | Nom de l'établissement |
| Type | restaurant, pizzeria, coiffeur, etc. |
| Adresse Complète | Adresse postale |
| Téléphone | Numéro de téléphone |
| Email | Adresse email (trouvée ou générée) |
| Site Web | URL du site web |
| Confiance Email | high/medium/low |
| Statut | nouveau/contacté/intéressé/client |
| Date Prospection | Date où le prospect a été ajouté |
| Notes | Remarques diverses |

**Tri automatique** : Département → Ville → Date

### Feuille 2: "Rapports Quotidiens"
**Une ligne par jour avec les stats**

| Date | Nouveaux Prospects | Emails Trouvés | Emails Générés | Emails Envoyés | Réponses | Villes |
|------|-------------------|----------------|----------------|----------------|----------|--------|
| 23/12/2024 | 15 | 5 | 10 | 12 | 2 | Courtry, Chelles |

### Feuille 3: "Rapports Hebdomadaires"
**Une ligne par semaine (généré le dimanche)**

| Semaine Du | Total Prospects | Emails Envoyés | Réponses | Taux | Clients Signés | Revenus | Top 3 Villes |
|------------|-----------------|----------------|----------|------|----------------|---------|--------------|
| 16/12/2024 | 85 | 70 | 4 | 5.7% | 1 | 1200€ | Courtry (30), Chelles (28), Meaux (27) |

### Feuille 4: "Rapports Mensuels"
**Une ligne par mois (généré en fin de mois)**

| Mois | Total | Emails | Réponses | Taux | Clients | Revenus | Départements | Villes | Meilleur Type |
|------|-------|--------|----------|------|---------|---------|--------------|--------|---------------|
| 12/2024 | 350 | 280 | 15 | 5.4% | 4 | 4800€ | 77, 93 | 18 | pizzeria (85) |

### Feuille 5: "Dashboard"
**Métriques globales en temps réel**

- Total Prospects
- Total Emails Envoyés
- Total Réponses
- Taux de Réponse Moyen
- Clients Signés
- Revenus Totaux

---

## 🤖 Mise à Jour Automatique

### Mode 1: Après Chaque Prospection

Le rapport se met à jour **automatiquement** quand tu lances :

```bash
python main.py
```

À la fin de la prospection, tu verras :
```
📊 Génération du rapport quotidien automatique...
✅ Données prospects mises à jour: 45 prospects
📊 RAPPORT QUOTIDIEN - 23/12/2024
🆕 Nouveaux prospects: 15
✅ Emails trouvés: 5
...
✅ Mise à jour terminée!
📂 Fichier: data/rapport_prospection.xlsx
```

### Mode 2: Prospection Automatique Quotidienne

Pour automatiser complètement :

```bash
python prospection_auto_quotidienne.py
```

Ce script :
1. Prospecte 1 ville différente chaque jour (rotation automatique)
2. Génère le rapport quotidien
3. Si dimanche → génère le rapport hebdomadaire
4. Si fin de mois → génère le rapport mensuel

### Mode 3: Rapport Seulement (Sans Prospecter)

Si tu as prospecté manuellement et veux juste mettre à jour les rapports :

```bash
python prospection_auto_quotidienne.py --rapport-only
```

---

## ⚙️ Automatisation Complète

### Linux / Mac (avec cron)

```bash
# Ouvre l'éditeur cron
crontab -e

# Ajoute cette ligne pour lancer tous les jours à 9h du matin
0 9 * * * cd /chemin/vers/agent_prospection && python3 prospection_auto_quotidienne.py >> logs/cron.log 2>&1
```

**Exemples d'horaires:**
```bash
0 9 * * *     # Tous les jours à 9h
0 9 * * 1-5   # Du lundi au vendredi à 9h
0 9,18 * * *  # Tous les jours à 9h et 18h
```

### Windows (avec Task Scheduler)

1. Ouvre le **Planificateur de tâches Windows**
2. Clique "Créer une tâche de base"
3. Nom: "Prospection Automatique"
4. Déclencheur: **Quotidien à 9h00**
5. Action: **Démarrer un programme**
   - Programme: `python.exe`
   - Arguments: `prospection_auto_quotidienne.py`
   - Dossier de départ: `C:\chemin\vers\agent_prospection`
6. Termine et active la tâche

---

## 📊 Utilisation du Fichier Excel

### Ouvrir et Consulter

```bash
# Le fichier se trouve ici:
data/rapport_prospection.xlsx
```

Double-clique dessus pour l'ouvrir avec Excel, LibreOffice ou Google Sheets.

### Trier et Filtrer

**Par département:**
1. Va sur la feuille "Prospects"
2. Clique sur les filtres (en-têtes)
3. Filtre la colonne "Département" = "77"

**Par statut:**
1. Filtre "Statut" = "nouveau" pour voir qui n'a pas encore été contacté
2. Filtre "Statut" = "intéressé" pour voir les prospects chauds

**Par ville:**
1. Filtre "Ville" pour voir tous les prospects d'une ville

### Exporter en PDF

Pour partager avec quelqu'un :
1. Ouvre le fichier Excel
2. Fichier → Enregistrer sous → PDF
3. Choisis les feuilles à inclure

---

## 🎨 Personnalisation

### Ajouter des Colonnes Personnalisées

Si tu veux ajouter des colonnes (ex: "Budget estimé", "Priorité"), édite `app/auto_reporter.py` :

```python
# Ligne ~80
headers = [
    'Département', 'Ville', 'Code Postal', 'Nom du Commerce', 
    'Type', 'Adresse Complète', 'Téléphone', 'Email', 
    'Site Web', 'Confiance Email', 'Statut', 
    'Date Prospection', 'Notes',
    'Budget Estimé',  # ← Nouvelle colonne
    'Priorité'        # ← Nouvelle colonne
]
```

### Changer les Couleurs

Les couleurs des headers sont définies dans chaque fonction `_setup_*_sheet` :

```python
# Bleu pour Prospects
header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")

# Vert pour Quotidien
header_fill = PatternFill(start_color="70AD47", end_color="70AD47", fill_type="solid")

# Orange pour Hebdomadaire
header_fill = PatternFill(start_color="FFC000", end_color="FFC000", fill_type="solid")

# Rouge pour Mensuel
header_fill = PatternFill(start_color="E74C3C", end_color="E74C3C", fill_type="solid")
```

---

## 💡 Cas d'Usage Pratiques

### Cas 1: Suivi Quotidien

**Matin (9h):**
- Script auto lance la prospection
- Nouveau rapport généré

**Soir (18h):**
- Ouvre `rapport_prospection.xlsx`
- Regarde la feuille "Rapports Quotidiens"
- Vois combien de prospects aujourd'hui

### Cas 2: Réunion Hebdomadaire

**Chaque lundi matin:**
1. Ouvre le rapport
2. Va sur "Rapports Hebdomadaires"
3. Regarde la ligne du dimanche précédent
4. Tu as tous les chiffres de la semaine

### Cas 3: Bilan Mensuel

**Fin de mois:**
1. Le rapport mensuel est généré automatiquement
2. Feuille "Rapports Mensuels"
3. Tu as tous les KPIs du mois
4. Parfait pour facturer tes clients ou faire ton bilan

### Cas 4: Prioriser les Appels

**Pour faire des appels téléphoniques:**
1. Ouvre "Prospects"
2. Filtre "Statut" = "nouveau"
3. Filtre "Téléphone" ≠ vide
4. Tri par "Ville" pour optimiser tes déplacements
5. Appelle dans l'ordre !

### Cas 5: Rapport Client

**Si un client te demande un rapport:**
1. Ouvre le fichier Excel
2. Filtre les données pertinentes
3. Copie dans un nouveau fichier
4. Enregistre en PDF
5. Envoie !

---

## 📈 Statistiques Disponibles

### Métriques Quotidiennes
- Nouveaux prospects du jour
- Emails trouvés vs générés
- Emails envoyés
- Réponses reçues
- Villes prospectées

### Métriques Hebdomadaires
- Total prospects de la semaine
- Taux de réponse
- Top 3 villes
- Évolution vs semaine précédente

### Métriques Mensuelles
- Performance globale du mois
- Départements couverts
- Nombre de villes
- Meilleur type de commerce
- ROI (si tu remplis les revenus)

---

## 🔧 Maintenance

### Sauvegarder le Fichier

**Important:** Le fichier Excel est précieux !

```bash
# Sauvegarde manuelle
cp data/rapport_prospection.xlsx data/rapport_prospection_backup_$(date +%Y%m%d).xlsx

# Ou automatique (ajoute à ton cron)
0 0 1 * * cp data/rapport_prospection.xlsx data/backup_$(date +%Y%m%d).xlsx
```

### Réinitialiser le Fichier

Si tu veux recommencer à zéro :

```bash
# Sauvegarde l'ancien
mv data/rapport_prospection.xlsx data/rapport_old.xlsx

# Relance le script, un nouveau fichier sera créé
python app/auto_reporter.py
```

### Corriger des Données Manuellement

Tu peux modifier le fichier Excel directement :
- Corrige un email
- Change un statut (nouveau → contacté)
- Ajoute des notes
- Remplis "Clients Signés" et "Revenus"

**Attention:** Ne modifie pas la structure (colonnes, headers)

---

## 🚨 Résolution de Problèmes

### "Fichier Excel corrompu"
→ Supprime et relance pour le recréer

### "Données manquantes"
→ Lance `python prospection_auto_quotidienne.py --rapport-only`

### "Les stats ne sont pas à jour"
→ Le fichier se met à jour automatiquement après chaque prospection

### "Je veux des stats d'il y a 2 mois"
→ Toutes les données sont dans le fichier, regarde les feuilles "Rapports Mensuels"

---

## 📚 Pour Aller Plus Loin

### Graphiques Automatiques

Tu peux ajouter des graphiques dans Excel :
1. Sélectionne les données d'une feuille
2. Insertion → Graphique
3. Choisis le type (courbe, barres, etc.)
4. Le graphique se mettra à jour automatiquement

### Intégration Google Sheets

Pour avoir le rapport en ligne :
1. Importe le fichier Excel dans Google Sheets
2. Active le partage
3. Le fichier reste synchronisé

### Alertes Automatiques

Pour recevoir des alertes par email quand des objectifs sont atteints, ajoute ce code dans `auto_reporter.py` :

```python
# Si plus de 50 prospects dans la journée
if new_prospects > 50:
    send_alert_email("🎉 Record battu ! 50+ prospects aujourd'hui")
```

---

## ✅ Checklist Quotidienne

- [ ] Le script auto a tourné (vérifier logs/prospection_auto.log)
- [ ] Le fichier Excel a été mis à jour
- [ ] Consulter le rapport quotidien
- [ ] Vérifier les nouveaux prospects
- [ ] Dimanche: Consulter le rapport hebdomadaire
- [ ] Fin de mois: Consulter le rapport mensuel

---

**💪 Avec ce système, tu as un suivi complet et automatique de toute ta prospection !**

*Documentation créée pour le système de reporting automatique*
*Dernière mise à jour: Décembre 2025*
