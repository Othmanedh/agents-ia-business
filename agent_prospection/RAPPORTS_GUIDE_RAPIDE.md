# 📊 Rapports Automatiques - Guide Rapide

## 🎯 En Bref

**Fichier unique qui se met à jour automatiquement:** `data/rapport_prospection.xlsx`

Ce fichier Excel contient :
- ✅ Tous tes prospects organisés par département/ville
- ✅ Rapport quotidien (chaque jour)
- ✅ Rapport hebdomadaire (chaque dimanche)
- ✅ Rapport mensuel (fin de mois)

---

## 🚀 Utilisation Simple

### Après Chaque Prospection

```bash
python main.py
```

→ Le rapport se met à jour automatiquement à la fin !

### Prospection Automatique Quotidienne

```bash
python prospection_auto_quotidienne.py
```

→ Prospecte 1 ville + génère le rapport

### Juste Mettre à Jour les Rapports

```bash
python prospection_auto_quotidienne.py --rapport-only
```

---

## 📁 Le Fichier Excel

### 5 Feuilles

1. **Prospects** - Liste complète par département/ville
2. **Rapports Quotidiens** - Stats de chaque jour
3. **Rapports Hebdomadaires** - Bilan chaque dimanche
4. **Rapports Mensuels** - Bilan fin de mois
5. **Dashboard** - Métriques globales

### Où le Trouver?

```
data/rapport_prospection.xlsx
```

Double-clique pour ouvrir avec Excel, LibreOffice ou Google Sheets.

---

## 🤖 Automatiser Complètement

### Linux/Mac (cron)

```bash
crontab -e

# Ajoute cette ligne (prospection tous les jours à 9h)
0 9 * * * cd /chemin/vers/agent_prospection && python3 prospection_auto_quotidienne.py >> logs/cron.log 2>&1
```

### Windows (Task Scheduler)

1. Ouvre "Planificateur de tâches"
2. "Créer une tâche de base"
3. Déclencheur: Quotidien à 9h
4. Action: `python.exe prospection_auto_quotidienne.py`

---

## 💡 Cas d'Usage Rapides

### Voir Tous les Prospects d'une Ville

1. Ouvre `rapport_prospection.xlsx`
2. Feuille "Prospects"
3. Filtre colonne "Ville" = ta ville

### Voir qui Contacter Aujourd'hui

1. Feuille "Prospects"
2. Filtre "Statut" = "nouveau"
3. Filtre "Téléphone" ≠ vide

### Stats de la Semaine

1. Feuille "Rapports Hebdomadaires"
2. Dernière ligne = cette semaine

### Bilan du Mois

1. Feuille "Rapports Mensuels"
2. Ligne du mois en cours

---

## 📊 Exemple de Rapport Quotidien

```
============================================================
📊 RAPPORT QUOTIDIEN - 23/12/2024
============================================================
🆕 Nouveaux prospects: 15
✅ Emails trouvés: 5
🔮 Emails générés: 10
📧 Emails envoyés: 12
💬 Réponses reçues: 2
🏙️  Villes: Courtry, Chelles
============================================================
```

---

## 🎯 Tri par Département

Le fichier organise automatiquement tes prospects par département :

- **77** - Seine-et-Marne
  - Courtry (15 prospects)
  - Chelles (22 prospects)
  - Meaux (18 prospects)
  
- **93** - Seine-Saint-Denis
  - Montreuil (12 prospects)
  - Bobigny (8 prospects)

---

## ⚙️ Options Avancées

### Test Rapide

```bash
python prospection_auto_quotidienne.py --test
```

→ Prospecte juste 1 ville pour tester

### Voir l'Aide

```bash
python prospection_auto_quotidienne.py --help
```

---

## 📚 Documentation Complète

Pour tout savoir sur le système de rapports :

→ Lis **RAPPORTS_AUTOMATIQUES.md**

---

**💪 Avec ce système, tu as un suivi complet et automatique !**

Plus besoin de copier/coller manuellement - tout est dans un seul fichier qui se met à jour automatiquement.
