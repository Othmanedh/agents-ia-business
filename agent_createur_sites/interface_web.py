"""
Interface Web - Agent Créateur de Sites
Application Flask pour créer des sites via interface graphique
"""

from flask import Flask, render_template, request, jsonify, send_from_directory
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))

from site_creator import AgentCreateurSites

app = Flask(__name__)
agent = AgentCreateurSites()

@app.route('/')
def index():
    """Page d'accueil - Formulaire de création"""
    return render_template('creator.html')

@app.route('/api/create_site', methods=['POST'])
def create_site():
    """API pour créer un site"""
    try:
        data = request.json
        
        # Crée le site
        result = agent.create_site(data)
        
        return jsonify({
            'success': True,
            'message': 'Site créé avec succès!',
            'site_path': result['site_path'],
            'files_created': result['files_created']
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Erreur: {str(e)}'
        }), 500

@app.route('/api/sites')
def list_sites():
    """API pour lister les sites"""
    sites = agent.list_sites()
    return jsonify(sites)

@app.route('/preview/<path:site_name>')
def preview_site(site_name):
    """Prévisualise un site"""
    return send_from_directory(f'generated_sites/{site_name}', 'index.html')

@app.route('/download/<path:site_name>')
def download_site(site_name):
    """Télécharge un site en ZIP"""
    import shutil
    
    site_path = f'generated_sites/{site_name}'
    zip_path = f'generated_sites/{site_name}.zip'
    
    # Crée le ZIP
    shutil.make_archive(site_path, 'zip', site_path)
    
    return send_from_directory('generated_sites', f'{site_name}.zip', as_attachment=True)


if __name__ == '__main__':
    # Crée le dossier templates
    os.makedirs('templates', exist_ok=True)
    
    print("\n" + "="*70)
    print("🎨 INTERFACE WEB - Agent Créateur de Sites")
    print("="*70)
    print("📱 Ouvre ton navigateur sur: http://localhost:5001")
    print("="*70 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5001)
