# 📚 INDEX - Agent IA de Prospection

**Bienvenue dans ton Agent IA de Prospection !**

Cet outil va t'aider à trouver automatiquement des clients pour tes services de développement web.

---

## 🎯 Par Où Commencer?

### 🚀 Si tu veux LANCER IMMÉDIATEMENT (5 minutes)
→ **Ouvre:** `QUICKSTART.md`
→ Configuration express + premier test

### 📖 Si tu veux COMPRENDRE le système complet
→ **Ouvre:** `README.md`
→ Documentation complète avec toutes les infos

### 💡 Si tu veux des EXEMPLES CONCRETS
→ **Ouvre:** `EXEMPLES.md`
→ 10 scénarios d'utilisation pratiques

### 💰 Si tu veux INVESTIR pour scale
→ **Ouvre:** `UPGRADE.md`
→ Guide d'intégration des APIs payantes

### 📊 Si tu veux une VUE D'ENSEMBLE
→ **Ouvre:** `OVERVIEW.md`
→ Résumé complet du projet

---

## 📁 Fichiers Principaux

### Configuration & Lancement
| Fichier | Description | Quand l'utiliser |
|---------|-------------|------------------|
| `config.py` | Configuration centrale (SMTP, villes, commerces) | **COMMENCE ICI** pour configurer |
| `main.py` | Script principal en ligne de commande | Pour lancer en terminal |
| `dashboard.py` | Interface web moderne | Pour une expérience visuelle |
| `requirements.txt` | Dépendances Python | Pour installer les packages |

### Modules Techniques
| Fichier | Description | Fonction |
|---------|-------------|----------|
| `app/prospector.py` | Recherche les commerces | Prospection automatique |
| `app/email_generator.py` | Génère les emails IA | Personnalisation |
| `app/email_sender.py` | Envoie les emails | Campagnes SMTP |
| `app/exporter.py` | Exporte en CSV/Excel | Analyse & reporting |

### Documentation
| Fichier | Description | Pour qui |
|---------|-------------|----------|
| `QUICKSTART.md` | Guide rapide 5 min | **Débutants - COMMENCE ICI** |
| `README.md` | Doc complète | Tous - référence principale |
| `EXEMPLES.md` | 10 cas d'usage | Utilisateurs intermédiaires |
| `UPGRADE.md` | Version payante | Utilisateurs avancés |
| `OVERVIEW.md` | Vue d'ensemble | Nouveaux utilisateurs |
| `RAPPORTS_AUTOMATIQUES.md` | Système de rapports Excel | **NOUVEAU - Important !** |

---

## 🎓 Parcours d'Apprentissage Recommandé

### Niveau 1: Débutant (Jour 1) - 30 minutes
1. ✅ Lis `QUICKSTART.md` (5 min)
2. ✅ Configure `config.py` (5 min)
3. ✅ Lance `python main.py` (5 min)
4. ✅ Vérifie les résultats (5 min)
5. ✅ Teste le dashboard web (10 min)

### Niveau 2: Utilisateur (Semaine 1) - 2 heures
1. ✅ Lis `README.md` en entier (30 min)
2. ✅ Configure SMTP correctement (20 min)
3. ✅ Teste 3 scénarios de `EXEMPLES.md` (40 min)
4. ✅ Envoie ta première campagne en mode TEST (30 min)

### Niveau 3: Expert (Mois 1) - Pratique continue
1. ✅ Maîtrise tous les scénarios de `EXEMPLES.md`
2. ✅ Personnalise les templates
3. ✅ Analyse les performances
4. ✅ Considère l'upgrade vers APIs payantes

---

## 💻 Commandes Rapides

### Installation
```bash
pip install -r requirements.txt
```

### Lancer l'Agent
```bash
# Version terminal (simple)
python main.py

# Version web (interface graphique)
python dashboard.py
# Puis ouvre: http://localhost:5000

# Prospection automatique quotidienne (NOUVEAU!)
python prospection_auto_quotidienne.py
```

### Rapports Automatiques
```bash
# Génère le rapport quotidien automatiquement
# (déjà inclus dans main.py)

# Génère rapport sans prospecter
python prospection_auto_quotidienne.py --rapport-only

# Test du système
python prospection_auto_quotidienne.py --test
```

### Tests
```bash
# Test de prospection
python app/prospector.py

# Test de génération d'emails
python app/email_generator.py

# Test d'export
python app/exporter.py
```

---

## 🎯 Objectifs par Phase

### Phase 1: Validation (Semaine 1-2) - GRATUIT
- [ ] Installer et configurer l'agent
- [ ] Prospecter 1-2 villes
- [ ] Générer 20-30 emails
- [ ] Envoyer 10 emails en mode TEST
- [ ] **OBJECTIF:** Signer 1er client (800-1000€)

### Phase 2: Première Campagne (Mois 1) - GRATUIT
- [ ] Prospecter 5-10 villes
- [ ] Envoyer 100-150 emails réels
- [ ] Exporter et analyser les résultats
- [ ] Optimiser les templates
- [ ] **OBJECTIF:** Signer 2-3 clients (2000-3000€)

### Phase 3: Scaling (Mois 2+) - INVESTISSEMENT 50-150€/mois
- [ ] Intégrer Hunter.io pour emails vérifiés
- [ ] Optionnel: Google Places API
- [ ] Automatiser avec cron
- [ ] Prospecter 10+ villes/mois
- [ ] **OBJECTIF:** 5-10 clients/mois (5000-10000€)

---

## 🔥 Quick Wins Rapides

### En 5 minutes
→ Lance `python main.py` pour voir l'agent en action

### En 15 minutes
→ Configure SMTP et envoie ton premier email de test

### En 1 heure
→ Prospecte 3 villes et génère 50 prospects

### En 1 jour
→ Lance ta première vraie campagne de 20 emails

---

## 📊 Métriques Clés à Suivre

### Prospection
- Nombre de prospects trouvés
- Taux d'emails valides
- Répartition par type de commerce

### Campagnes
- Emails envoyés
- Taux d'ouverture (si tracking activé)
- Taux de réponse
- Conversion (clients signés)

### Business
- Revenus générés
- ROI (revenus vs coût outils)
- Temps économisé

---

## 🚨 Points d'Attention

### ⚠️ Avant de Commencer
- Configure BIEN ton SMTP dans `config.py`
- Commence TOUJOURS en mode TEST (dry_run=True)
- Ne envoie PAS plus de 50 emails/jour au début
- Respecte le RGPD (B2B uniquement)

### ⚠️ Pendant l'Utilisation
- Laisse 60 secondes minimum entre les emails
- Vérifie régulièrement ta réputation email
- Sauvegarde ta base de données
- Analyse tes performances

### ⚠️ Pour Scale
- N'investis dans les APIs qu'après avoir testé gratuitement
- Upgrade progressivement (une API à la fois)
- Mesure ton ROI à chaque étape
- 1 client signé doit couvrir 10x le coût mensuel

---

## 🎓 Ressources Externes

### Configuration Email
- **Gmail:** https://myaccount.google.com/apppasswords
- **OVH:** https://www.ovh.com/fr/emails/
- **Outlook:** https://outlook.live.com/

### APIs (version payante)
- **Google Places:** https://console.cloud.google.com/
- **Hunter.io:** https://hunter.io/
- **Claude API:** https://console.anthropic.com/

### Outils Complémentaires
- **SQLite Browser:** https://sqlitebrowser.org/ (pour voir la DB)
- **VS Code:** https://code.visualstudio.com/ (éditeur recommandé)

---

## 🆘 Besoin d'Aide?

### Problème Technique?
1. Vérifie `README.md` section "Problèmes courants"
2. Consulte `EXEMPLES.md` pour les cas d'usage
3. Relis `QUICKSTART.md` étape par étape

### Erreur Fréquente?
- **Erreur SMTP:** Vérifie `config.py` et mot de passe d'app
- **Pas d'emails:** Normal, ~60% des commerces n'ont pas de site
- **DB verrouillée:** Ferme tous les Python et redémarre

---

## ✅ Checklist de Premier Démarrage

Avant de vraiment commencer, assure-toi d'avoir:

- [ ] Lu `QUICKSTART.md` en entier
- [ ] Installé les dépendances (`pip install -r requirements.txt`)
- [ ] Configuré `config.py` avec ton email SMTP
- [ ] Testé la connexion SMTP
- [ ] Lancé un premier test avec `python main.py`
- [ ] Vérifié que la base de données se crée bien
- [ ] Compris le mode TEST vs mode RÉEL

**Si tu as tout coché: TU ES PRÊT ! 🚀**

---

## 🎉 Félicitations !

Tu as maintenant un agent IA complet pour automatiser ta prospection.

**Prochaine étape:** Ouvre `QUICKSTART.md` et lance ton premier test !

**Remember:**
- Commence petit
- Teste en mode DRY_RUN d'abord
- Analyse tes résultats
- Scale progressivement
- Respecte le RGPD

**Bon courage et bonnes prospections ! 💪**

---

*Agent IA de Prospection v1.0.0*
*Documentation créée par Claude pour Othmane*
*Décembre 2025*
