"""
Dashboard Web pour l'Agent IA de Prospection
Interface graphique pour piloter l'agent
"""

from flask import Flask, render_template, jsonify, request, redirect, url_for
import sqlite3
import sys
import os

# Ajoute le dossier app au path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))

from prospector import ProspectingAgent
from email_generator import AIEmailGenerator
from email_sender import EmailSender

app = Flask(__name__)
app.config['SECRET_KEY'] = 'votre-cle-secrete-ici'

# Initialise les modules
prospector = ProspectingAgent()
email_generator = AIEmailGenerator()
email_sender = EmailSender()

@app.route('/')
def index():
    """Page d'accueil avec le dashboard"""
    return render_template('dashboard.html')

@app.route('/api/stats')
def get_stats():
    """API pour récupérer les statistiques"""
    conn = sqlite3.connect(prospector.db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    # Total prospects
    cursor.execute("SELECT COUNT(*) as total FROM prospects")
    total = cursor.fetchone()['total']
    
    # Par statut
    cursor.execute("""
        SELECT status, COUNT(*) as count 
        FROM prospects 
        GROUP BY status
    """)
    by_status = {row['status']: row['count'] for row in cursor.fetchall()}
    
    # Emails haute confiance
    cursor.execute("""
        SELECT COUNT(*) as count 
        FROM prospects 
        WHERE email_confidence = 'high'
    """)
    high_confidence = cursor.fetchone()['count']
    
    # Campagnes envoyées
    cursor.execute("SELECT COUNT(*) as total FROM email_campaigns")
    total_sent = cursor.fetchone()['total']
    
    # Taux de réponse
    cursor.execute("""
        SELECT COUNT(*) as count 
        FROM email_campaigns 
        WHERE replied = 1
    """)
    replied = cursor.fetchone()['count']
    reply_rate = (replied / total_sent * 100) if total_sent > 0 else 0
    
    conn.close()
    
    return jsonify({
        'total_prospects': total,
        'by_status': by_status,
        'high_confidence_emails': high_confidence,
        'total_emails_sent': total_sent,
        'reply_rate': f"{reply_rate:.1f}%"
    })

@app.route('/api/prospects')
def get_prospects():
    """API pour récupérer la liste des prospects"""
    status = request.args.get('status', None)
    limit = request.args.get('limit', 50, type=int)
    
    conn = sqlite3.connect(prospector.db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    if status:
        cursor.execute("""
            SELECT * FROM prospects 
            WHERE status = ?
            ORDER BY created_at DESC
            LIMIT ?
        """, (status, limit))
    else:
        cursor.execute("""
            SELECT * FROM prospects 
            ORDER BY created_at DESC
            LIMIT ?
        """, (limit,))
    
    prospects = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    return jsonify(prospects)

@app.route('/api/prospect_city', methods=['POST'])
def prospect_city():
    """API pour lancer la prospection d'une ville"""
    data = request.json
    
    city = data.get('city')
    postal_code = data.get('postal_code')
    business_types = data.get('business_types', [])
    
    if not city or not postal_code:
        return jsonify({'error': 'Ville et code postal requis'}), 400
    
    # Lance la prospection
    results = prospector.prospect_city(city, postal_code, business_types)
    
    return jsonify({
        'success': True,
        'results': results
    })

@app.route('/api/generate_emails', methods=['POST'])
def generate_emails():
    """API pour générer les emails pour les nouveaux prospects"""
    
    # Récupère les prospects non contactés
    prospects = prospector.get_prospects_for_campaign(status='nouveau')
    
    if not prospects:
        return jsonify({'error': 'Aucun prospect à contacter'}), 404
    
    # Génère les emails
    prospects_with_emails = email_generator.batch_generate(prospects)
    
    return jsonify({
        'success': True,
        'count': len(prospects_with_emails),
        'preview': {
            'business_name': prospects_with_emails[0]['prospect']['business_name'],
            'subject': prospects_with_emails[0]['email']['subject'],
            'message': prospects_with_emails[0]['email']['message'][:200] + '...'
        } if prospects_with_emails else None
    })

@app.route('/api/send_campaign', methods=['POST'])
def send_campaign():
    """API pour envoyer une campagne d'emails"""
    data = request.json
    dry_run = data.get('dry_run', True)
    
    # Récupère les prospects
    prospects = prospector.get_prospects_for_campaign(status='nouveau')
    
    if not prospects:
        return jsonify({'error': 'Aucun prospect à contacter'}), 404
    
    # Génère et envoie
    prospects_with_emails = email_generator.batch_generate(prospects)
    results = email_sender.send_campaign(
        prospects_with_emails,
        delay_seconds=60,
        dry_run=dry_run
    )
    
    return jsonify({
        'success': True,
        'results': results
    })

@app.route('/api/update_prospect/<int:prospect_id>', methods=['PUT'])
def update_prospect(prospect_id):
    """API pour mettre à jour un prospect"""
    data = request.json
    
    conn = sqlite3.connect(prospector.db_path)
    cursor = conn.cursor()
    
    # Met à jour les champs fournis
    updates = []
    values = []
    
    for field in ['status', 'notes', 'email']:
        if field in data:
            updates.append(f"{field} = ?")
            values.append(data[field])
    
    if updates:
        values.append(prospect_id)
        query = f"UPDATE prospects SET {', '.join(updates)} WHERE id = ?"
        cursor.execute(query, values)
        conn.commit()
    
    conn.close()
    
    return jsonify({'success': True})

@app.route('/prospects')
def prospects_page():
    """Page de gestion des prospects"""
    return render_template('prospects.html')

@app.route('/campaign')
def campaign_page():
    """Page de lancement de campagne"""
    return render_template('campaign.html')

@app.route('/settings')
def settings_page():
    """Page de configuration"""
    return render_template('settings.html')


if __name__ == '__main__':
    # Crée le dossier templates s'il n'existe pas
    os.makedirs('templates', exist_ok=True)
    
    print("\n" + "="*60)
    print("🌐 DASHBOARD WEB - Agent IA de Prospection")
    print("="*60)
    print("📱 Ouvre ton navigateur sur: http://localhost:5000")
    print("="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
