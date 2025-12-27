"""
Générateur de Messages IA
Utilise Claude API pour personnaliser les emails de prospection
"""

import json
import os
from typing import Dict, List
from datetime import datetime

class AIEmailGenerator:
    """Génère des emails personnalisés avec l'IA"""
    
    def __init__(self):
        self.templates = self.load_templates()
    
    def load_templates(self) -> Dict:
        """Charge les templates d'emails"""
        return {
            'restaurant': {
                'pain_points': [
                    "peu de visibilité en ligne",
                    "clients qui cherchent sur Google Maps mais ne trouvent pas le site",
                    "difficile de montrer la carte et l'ambiance"
                ],
                'benefits': [
                    "site web avec votre carte en ligne",
                    "réservation directe sans passer par des plateformes",
                    "galerie photos de vos plats",
                    "visible sur Google 24/7"
                ]
            },
            'pizzeria': {
                'pain_points': [
                    "dépendance aux plateformes de livraison (Uber Eats, Deliveroo)",
                    "commissions élevées de 30%",
                    "difficulté à fidéliser les clients"
                ],
                'benefits': [
                    "système de commande en ligne direct (0% de commission)",
                    "votre propre carte visible 24/7",
                    "programme de fidélité intégré",
                    "augmentez vos marges de 30%"
                ]
            },
            'coiffeur': {
                'pain_points': [
                    "gestion des rendez-vous par téléphone chronophage",
                    "clients qui oublient leur RDV",
                    "difficile de montrer votre travail"
                ],
                'benefits': [
                    "prise de RDV en ligne 24/7",
                    "rappels automatiques par SMS/email",
                    "galerie de vos créations",
                    "libérez du temps pour vos clients"
                ]
            },
            'garage automobile': {
                'pain_points': [
                    "clients qui vont vers les grandes enseignes",
                    "difficulté à montrer votre expertise",
                    "pas de visibilité sur vos tarifs"
                ],
                'benefits': [
                    "site web professionnel qui inspire confiance",
                    "section 'devis en ligne'",
                    "témoignages clients visibles",
                    "concurrencez les grandes enseignes"
                ]
            },
            'boulangerie': {
                'pain_points': [
                    "clients qui ne connaissent pas vos spécialités",
                    "difficile de communiquer sur vos produits artisanaux"
                ],
                'benefits': [
                    "vitrine en ligne de vos créations",
                    "horaires et infos toujours à jour",
                    "valorisez votre savoir-faire artisanal"
                ]
            },
            'default': {
                'pain_points': [
                    "peu de visibilité en ligne",
                    "concurrence sur les plateformes"
                ],
                'benefits': [
                    "présence professionnelle sur internet",
                    "visible 24/7 sur Google",
                    "site moderne et responsive"
                ]
            }
        }
    
    def generate_email_simple(self, prospect: Dict) -> Dict:
        """
        Génère un email personnalisé de manière simple (sans API)
        Utilise des templates intelligents
        """
        business_type = prospect.get('business_type', 'default')
        business_name = prospect.get('business_name', 'votre établissement')
        city = prospect.get('city', 'votre ville')
        
        # Récupère le template approprié
        template_info = self.templates.get(business_type, self.templates['default'])
        
        # Sélectionne un pain point et un bénéfice
        pain_point = template_info['pain_points'][0]
        main_benefit = template_info['benefits'][0]
        
        # Génère le sujet
        subjects = [
            f"Site web pour {business_name} - Devis gratuit",
            f"Augmentez votre visibilité à {city}",
            f"Votre présence en ligne clé en main",
            f"Site web professionnel pour votre {business_type}"
        ]
        
        subject = subjects[0]
        
        # Génère le corps du message
        message = f"""Bonjour,

Je suis Othmane, développeur web spécialisé dans les sites pour les commerces locaux.

J'ai remarqué que {business_name} n'a pas encore de site web professionnel. Dans le secteur du {business_type}, cela représente une vraie opportunité manquée, notamment pour {pain_point}.

Je crée des sites web modernes et efficaces spécialement conçus pour les {business_type}s, avec :
✓ {main_benefit}
✓ {template_info['benefits'][1] if len(template_info['benefits']) > 1 else 'Design moderne et professionnel'}
✓ {template_info['benefits'][2] if len(template_info['benefits']) > 2 else 'Compatible mobile et tablette'}

Prix fixe sans surprise : à partir de 800€ (possibilité de paiement en 3 fois)
Livraison en 2 semaines
Maintenance et modifications gratuites pendant 3 mois

Si vous êtes intéressé, je serais ravi de vous montrer des exemples de mes réalisations et de discuter de votre projet.

Êtes-vous disponible pour un échange de 15 minutes cette semaine ?

Cordialement,
Othmane
Développeur Web Freelance
📱 [Votre téléphone]
🌐 [Votre site portfolio]
"""
        
        return {
            'subject': subject,
            'message': message,
            'personalization_score': 0.7,
            'template_used': business_type
        }
    
    def generate_email_with_ai(self, prospect: Dict, api_key: str = None) -> Dict:
        """
        Génère un email ultra-personnalisé avec Claude API
        (À activer quand tu veux investir dans l'API)
        """
        if not api_key:
            # Fallback sur la génération simple
            return self.generate_email_simple(prospect)
        
        # Code pour utiliser Claude API (désactivé pour l'instant)
        # try:
        #     import anthropic
        #     
        #     client = anthropic.Anthropic(api_key=api_key)
        #     
        #     prompt = f"""
        #     Génère un email de prospection personnalisé pour :
        #     - Commerce: {prospect['business_name']}
        #     - Type: {prospect['business_type']}
        #     - Ville: {prospect['city']}
        #     
        #     Le ton doit être professionnel mais chaleureux, en français.
        #     Mets en avant les bénéfices concrets d'avoir un site web.
        #     Email court (maximum 150 mots).
        #     """
        #     
        #     message = client.messages.create(
        #         model="claude-sonnet-4-20250514",
        #         max_tokens=500,
        #         messages=[{"role": "user", "content": prompt}]
        #     )
        #     
        #     return {
        #         'subject': f"Site web pour {prospect['business_name']}",
        #         'message': message.content[0].text,
        #         'personalization_score': 0.95,
        #         'generated_by': 'claude_api'
        #     }
        #     
        # except Exception as e:
        #     return self.generate_email_simple(prospect)
        
        return self.generate_email_simple(prospect)
    
    def generate_follow_up(self, prospect: Dict, attempt_number: int) -> Dict:
        """Génère un email de relance"""
        
        business_name = prospect.get('business_name', 'votre établissement')
        
        if attempt_number == 2:
            subject = f"Re: Site web pour {business_name}"
            message = f"""Bonjour,

Je reviens vers vous concernant mon message de la semaine dernière sur la création d'un site web pour {business_name}.

Avez-vous eu le temps d'y réfléchir ?

Je reste disponible pour un échange rapide si vous souhaitez en savoir plus.

Bonne journée,
Othmane"""
        
        elif attempt_number == 3:
            subject = f"Dernière relance - Site web {business_name}"
            message = f"""Bonjour,

C'est ma dernière relance concernant la création de votre site web.

Si vous n'êtes pas intéressé, pas de souci - vous pouvez simplement ignorer ce message.

Dans le cas contraire, je reste à votre disposition.

Cordialement,
Othmane"""
        
        else:
            return self.generate_email_simple(prospect)
        
        return {
            'subject': subject,
            'message': message,
            'is_follow_up': True,
            'attempt_number': attempt_number
        }
    
    def batch_generate(self, prospects: List[Dict], use_ai: bool = False) -> List[Dict]:
        """Génère des emails pour une liste de prospects"""
        
        print(f"\n✍️  Génération de {len(prospects)} emails personnalisés...")
        
        results = []
        for i, prospect in enumerate(prospects, 1):
            print(f"   [{i}/{len(prospects)}] {prospect['business_name']}")
            
            if use_ai:
                email = self.generate_email_with_ai(prospect)
            else:
                email = self.generate_email_simple(prospect)
            
            results.append({
                'prospect': prospect,
                'email': email
            })
        
        print(f"✅ {len(results)} emails générés\n")
        return results
    
    def preview_email(self, email_data: Dict):
        """Affiche un aperçu de l'email"""
        print("\n" + "="*60)
        print("📧 APERÇU DE L'EMAIL")
        print("="*60)
        print(f"Sujet: {email_data['subject']}")
        print("-"*60)
        print(email_data['message'])
        print("="*60 + "\n")


if __name__ == "__main__":
    # Test du générateur
    generator = AIEmailGenerator()
    
    # Test avec un prospect pizzeria
    test_prospect = {
        'business_name': 'Pizza Bella',
        'business_type': 'pizzeria',
        'city': 'Courtry',
        'email': 'contact@pizzabella.fr'
    }
    
    email = generator.generate_email_simple(test_prospect)
    generator.preview_email(email)
