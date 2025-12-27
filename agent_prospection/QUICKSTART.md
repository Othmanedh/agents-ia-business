# 🚀 Guide de Démarrage Rapide - 5 Minutes

## Étape 1: Installation (2 min)

```bash
# Dans le dossier agent_prospection
pip install -r requirements.txt
```

## Étape 2: Configure ton Email (1 min)

**Pour Gmail:**

1. Va sur: https://myaccount.google.com/apppasswords
2. Génère un mot de passe d'application
3. Édite `app/email_sender.py` ligne 17-22:

```python
self.smtp_config = {
    'smtp_server': 'smtp.gmail.com',
    'smtp_port': 587,
    'email': 'TON_EMAIL@gmail.com',        # ← Change ici
    'password': 'xxxx xxxx xxxx xxxx',      # ← Mot de passe app ici
    'from_name': 'Othmane - Dev Web'        # ← Ton nom
}
```

## Étape 3: Premier Test (2 min)

### Option A: Mode Terminal (Simple)
```bash
python main.py
```

### Option B: Dashboard Web (Plus joli)
```bash
python dashboard.py
# Ouvre: http://localhost:5000
```

---

## ✅ Premier Test Réussi ?

### Tu devrais voir:
```
🎯 PROSPECTION DE COURTRY (77181)
🔍 Recherche des commerces...
✅ 6 commerces trouvés

[1/6] 🏪 Pizza Bella
   🔮 Email probable: contact@pizzabella.fr
   
📊 RÉSUMÉ
🏪 Commerces trouvés: 6
✅ Emails réels: 2
🔮 Emails probables: 4
```

---

## 🎯 Maintenant, Lance Ta Première Vraie Campagne

### 1. Personnalise les villes dans `main.py`:
```python
cities_to_prospect = [
    {'city': 'Courtry', 'postal_code': '77181'},
    {'city': 'TaVille', 'postal_code': '12345'},  # ← Ajoute tes villes
]
```

### 2. Lance la prospection:
```bash
python main.py
```

### 3. Teste l'envoi (MODE TEST - ne envoie pas vraiment):
Dans `main.py`, ligne 89, décommente:
```python
orchestrator.send_prepared_campaign(dry_run=True)  # dry_run=True = TEST
```

Puis:
```bash
python main.py
```

### 4. Si tout est OK, envoie pour de vrai:
```python
orchestrator.send_prepared_campaign(dry_run=False)  # ⚠️ Envoi réel !
```

---

## 💡 Conseil de Démarrage

**Commence PETIT:**
1. Teste sur ta propre ville
2. Envoie à 10 prospects max
3. Attends les réponses (48h)
4. Ajuste ton message
5. Scale progressivement

**Ne brûle pas ta réputation email:**
- Max 50 emails/jour au début
- Laisse 60 secondes entre chaque
- Utilise toujours le mode TEST d'abord

---

## 🆘 Problème ?

**Erreur SMTP:**
```bash
python
>>> from app.email_sender import EmailSender
>>> sender = EmailSender()
>>> sender.test_smtp_connection()
```

**Pas d'emails trouvés:**
- Normal ! ~60% des commerces n'ont pas de site
- Les emails "probables" marchent à ~30%

**Base de données verrouillée:**
- Ferme tous les terminaux Python
- Redémarre

---

## 📚 Prochaines Étapes

1. Lis le `README.md` complet pour plus de détails
2. Personnalise les templates dans `app/email_generator.py`
3. Utilise le dashboard web pour un meilleur confort

---

## 🎉 Tu es Prêt !

L'agent est opérationnel. Maintenant, prospecte intelligemment et trouve tes premiers clients ! 💪
