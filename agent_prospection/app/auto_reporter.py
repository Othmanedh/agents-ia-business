"""
Système de Reporting Automatique
Génère des rapports quotidiens, hebdomadaires et mensuels dans un fichier Excel unique
"""

import sqlite3
from datetime import datetime, timedelta
from typing import Dict, List
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import os

class AutoReporter:
    """Génère automatiquement des rapports de prospection"""
    
    def __init__(self, db_path: str = "data/prospects.db", 
                 report_file: str = "data/rapport_prospection.xlsx"):
        self.db_path = db_path
        self.report_file = report_file
        self.init_report_file()
    
    def init_report_file(self):
        """Initialise le fichier Excel s'il n'existe pas"""
        if not os.path.exists(self.report_file):
            wb = openpyxl.Workbook()
            
            # Feuille 1: Prospects par Département/Ville
            ws_prospects = wb.active
            ws_prospects.title = "Prospects"
            self._setup_prospects_sheet(ws_prospects)
            
            # Feuille 2: Rapports Quotidiens
            ws_daily = wb.create_sheet("Rapports Quotidiens")
            self._setup_daily_sheet(ws_daily)
            
            # Feuille 3: Rapports Hebdomadaires
            ws_weekly = wb.create_sheet("Rapports Hebdomadaires")
            self._setup_weekly_sheet(ws_weekly)
            
            # Feuille 4: Rapports Mensuels
            ws_monthly = wb.create_sheet("Rapports Mensuels")
            self._setup_monthly_sheet(ws_monthly)
            
            # Feuille 5: Dashboard Global
            ws_dashboard = wb.create_sheet("Dashboard")
            self._setup_dashboard_sheet(ws_dashboard)
            
            wb.save(self.report_file)
            print(f"✅ Fichier de rapport créé: {self.report_file}")
    
    def _setup_prospects_sheet(self, ws):
        """Configure la feuille des prospects"""
        headers = [
            'Département', 'Ville', 'Code Postal', 'Nom du Commerce', 
            'Type', 'Adresse Complète', 'Téléphone', 'Email', 
            'Site Web', 'Confiance Email', 'Statut', 
            'Date Prospection', 'Notes'
        ]
        
        # Style des headers
        header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
        header_font = Font(bold=True, color="FFFFFF", size=11)
        
        for col_num, header in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col_num)
            cell.value = header
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center', vertical='center')
        
        # Ajuste les largeurs
        ws.column_dimensions['A'].width = 12  # Département
        ws.column_dimensions['B'].width = 20  # Ville
        ws.column_dimensions['C'].width = 12  # Code Postal
        ws.column_dimensions['D'].width = 30  # Nom Commerce
        ws.column_dimensions['E'].width = 18  # Type
        ws.column_dimensions['F'].width = 35  # Adresse
        ws.column_dimensions['G'].width = 18  # Téléphone
        ws.column_dimensions['H'].width = 30  # Email
        ws.column_dimensions['I'].width = 30  # Site Web
        ws.column_dimensions['J'].width = 15  # Confiance
        ws.column_dimensions['K'].width = 12  # Statut
        ws.column_dimensions['L'].width = 18  # Date
        ws.column_dimensions['M'].width = 40  # Notes
    
    def _setup_daily_sheet(self, ws):
        """Configure la feuille des rapports quotidiens"""
        headers = [
            'Date', 'Nouveaux Prospects', 'Emails Trouvés', 'Emails Générés',
            'Emails Envoyés', 'Réponses Reçues', 'Villes Prospectées'
        ]
        
        header_fill = PatternFill(start_color="70AD47", end_color="70AD47", fill_type="solid")
        header_font = Font(bold=True, color="FFFFFF", size=11)
        
        for col_num, header in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col_num)
            cell.value = header
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center', vertical='center')
        
        ws.column_dimensions['A'].width = 15
        ws.column_dimensions['B'].width = 18
        ws.column_dimensions['C'].width = 15
        ws.column_dimensions['D'].width = 15
        ws.column_dimensions['E'].width = 15
        ws.column_dimensions['F'].width = 16
        ws.column_dimensions['G'].width = 30
    
    def _setup_weekly_sheet(self, ws):
        """Configure la feuille des rapports hebdomadaires"""
        headers = [
            'Semaine Du', 'Total Prospects', 'Emails Envoyés', 'Réponses',
            'Taux Réponse', 'Clients Signés', 'Revenus Estimés', 'Top 3 Villes'
        ]
        
        header_fill = PatternFill(start_color="FFC000", end_color="FFC000", fill_type="solid")
        header_font = Font(bold=True, color="000000", size=11)
        
        for col_num, header in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col_num)
            cell.value = header
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center', vertical='center')
        
        ws.column_dimensions['A'].width = 15
        ws.column_dimensions['B'].width = 15
        ws.column_dimensions['C'].width = 15
        ws.column_dimensions['D'].width = 12
        ws.column_dimensions['E'].width = 15
        ws.column_dimensions['F'].width = 15
        ws.column_dimensions['G'].width = 18
        ws.column_dimensions['H'].width = 35
    
    def _setup_monthly_sheet(self, ws):
        """Configure la feuille des rapports mensuels"""
        headers = [
            'Mois', 'Total Prospects', 'Emails Envoyés', 'Réponses',
            'Taux Réponse', 'Clients Signés', 'Revenus', 'Départements Couverts',
            'Villes Prospectées', 'Meilleur Type Commerce'
        ]
        
        header_fill = PatternFill(start_color="E74C3C", end_color="E74C3C", fill_type="solid")
        header_font = Font(bold=True, color="FFFFFF", size=11)
        
        for col_num, header in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col_num)
            cell.value = header
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center', vertical='center')
        
        for i in range(1, 11):
            ws.column_dimensions[get_column_letter(i)].width = 18
    
    def _setup_dashboard_sheet(self, ws):
        """Configure la feuille du dashboard global"""
        # Titre
        ws['A1'] = "📊 DASHBOARD GLOBAL - PROSPECTION"
        ws['A1'].font = Font(bold=True, size=16, color="4472C4")
        ws.merge_cells('A1:D1')
        
        # Métriques clés
        ws['A3'] = "MÉTRIQUES GLOBALES"
        ws['A3'].font = Font(bold=True, size=12)
        
        metrics = [
            ('A4', 'Total Prospects'),
            ('A5', 'Total Emails Envoyés'),
            ('A6', 'Total Réponses'),
            ('A7', 'Taux de Réponse Moyen'),
            ('A8', 'Clients Signés'),
            ('A9', 'Revenus Totaux')
        ]
        
        for cell, label in metrics:
            ws[cell] = label
            ws[cell].font = Font(bold=True)
    
    def extract_department_from_postal(self, postal_code: str) -> str:
        """Extrait le département du code postal"""
        if not postal_code:
            return "Inconnu"
        
        # Les 2 premiers chiffres = département
        dept = postal_code[:2]
        
        # Départements spéciaux
        if dept in ['97', '98']:  # DOM-TOM
            dept = postal_code[:3]
        
        return dept
    
    def update_prospects_data(self):
        """Met à jour la liste des prospects dans Excel"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        # Récupère tous les prospects
        cursor.execute("""
            SELECT * FROM prospects 
            ORDER BY postal_code, city, created_at DESC
        """)
        prospects = cursor.fetchall()
        conn.close()
        
        # Charge le fichier Excel
        wb = openpyxl.load_workbook(self.report_file)
        ws = wb['Prospects']
        
        # Efface les anciennes données (garde les headers)
        ws.delete_rows(2, ws.max_row)
        
        # Ajoute les prospects
        for row_num, prospect in enumerate(prospects, 2):
            dept = self.extract_department_from_postal(prospect['postal_code'])
            
            data = [
                dept,
                prospect['city'],
                prospect['postal_code'],
                prospect['business_name'],
                prospect['business_type'] or '',
                prospect['address'] or '',
                prospect['phone'] or '',
                prospect['email'] or '',
                prospect['website'] or '',
                prospect['email_confidence'] or '',
                prospect['status'],
                prospect['created_at'][:10] if prospect['created_at'] else '',
                prospect['notes'] or ''
            ]
            
            for col_num, value in enumerate(data, 1):
                cell = ws.cell(row=row_num, column=col_num)
                cell.value = value
                
                # Style selon le statut
                if col_num == 11:  # Colonne statut
                    if value == 'nouveau':
                        cell.fill = PatternFill(start_color="E3F2FD", end_color="E3F2FD", fill_type="solid")
                    elif value == 'contacté':
                        cell.fill = PatternFill(start_color="FFF3E0", end_color="FFF3E0", fill_type="solid")
                    elif value == 'intéressé':
                        cell.fill = PatternFill(start_color="E8F5E9", end_color="E8F5E9", fill_type="solid")
        
        wb.save(self.report_file)
        print(f"✅ Données prospects mises à jour: {len(prospects)} prospects")
    
    def generate_daily_report(self):
        """Génère le rapport quotidien"""
        today = datetime.now().date()
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Stats du jour
        cursor.execute("""
            SELECT COUNT(*) FROM prospects 
            WHERE DATE(created_at) = ?
        """, (today,))
        new_prospects = cursor.fetchone()[0]
        
        cursor.execute("""
            SELECT COUNT(*) FROM prospects 
            WHERE DATE(created_at) = ? AND email_confidence = 'high'
        """, (today,))
        emails_found = cursor.fetchone()[0]
        
        cursor.execute("""
            SELECT COUNT(*) FROM prospects 
            WHERE DATE(created_at) = ? AND email_confidence IN ('medium', 'low')
        """, (today,))
        emails_generated = cursor.fetchone()[0]
        
        cursor.execute("""
            SELECT COUNT(*) FROM email_campaigns 
            WHERE DATE(sent_at) = ?
        """, (today,))
        emails_sent = cursor.fetchone()[0]
        
        cursor.execute("""
            SELECT COUNT(*) FROM email_campaigns 
            WHERE DATE(sent_at) = ? AND replied = 1
        """, (today,))
        replies = cursor.fetchone()[0]
        
        cursor.execute("""
            SELECT city FROM prospects 
            WHERE DATE(created_at) = ?
        """, (today,))
        cities_list = [row[0] for row in cursor.fetchall()]
        cities = ', '.join(sorted(set(cities_list))) if cities_list else ''
        
        conn.close()
        
        # Ajoute au fichier Excel
        wb = openpyxl.load_workbook(self.report_file)
        ws = wb['Rapports Quotidiens']
        
        # Trouve la prochaine ligne vide
        next_row = ws.max_row + 1
        
        data = [
            today.strftime("%Y-%m-%d"),
            new_prospects,
            emails_found,
            emails_generated,
            emails_sent,
            replies,
            cities
        ]
        
        for col_num, value in enumerate(data, 1):
            ws.cell(row=next_row, column=col_num, value=value)
        
        wb.save(self.report_file)
        
        print(f"\n{'='*60}")
        print(f"📊 RAPPORT QUOTIDIEN - {today.strftime('%d/%m/%Y')}")
        print(f"{'='*60}")
        print(f"🆕 Nouveaux prospects: {new_prospects}")
        print(f"✅ Emails trouvés: {emails_found}")
        print(f"🔮 Emails générés: {emails_generated}")
        print(f"📧 Emails envoyés: {emails_sent}")
        print(f"💬 Réponses reçues: {replies}")
        print(f"🏙️  Villes: {cities if cities else 'Aucune'}")
        print(f"{'='*60}\n")
        
        return data
    
    def generate_weekly_report(self):
        """Génère le rapport hebdomadaire (dimanche)"""
        today = datetime.now().date()
        week_start = today - timedelta(days=today.weekday() + 1)  # Lundi dernier
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Stats de la semaine
        cursor.execute("""
            SELECT COUNT(*) FROM prospects 
            WHERE DATE(created_at) >= ?
        """, (week_start,))
        total_prospects = cursor.fetchone()[0]
        
        cursor.execute("""
            SELECT COUNT(*) FROM email_campaigns 
            WHERE DATE(sent_at) >= ?
        """, (week_start,))
        emails_sent = cursor.fetchone()[0]
        
        cursor.execute("""
            SELECT COUNT(*) FROM email_campaigns 
            WHERE DATE(sent_at) >= ? AND replied = 1
        """, (week_start,))
        replies = cursor.fetchone()[0]
        
        response_rate = f"{(replies/emails_sent*100):.1f}%" if emails_sent > 0 else "0%"
        
        # Top 3 villes
        cursor.execute("""
            SELECT city, COUNT(*) as count FROM prospects 
            WHERE DATE(created_at) >= ?
            GROUP BY city
            ORDER BY count DESC
            LIMIT 3
        """, (week_start,))
        top_cities = cursor.fetchall()
        top_cities_str = ', '.join([f"{city} ({count})" for city, count in top_cities])
        
        conn.close()
        
        # Ajoute au fichier Excel
        wb = openpyxl.load_workbook(self.report_file)
        ws = wb['Rapports Hebdomadaires']
        
        next_row = ws.max_row + 1
        
        data = [
            week_start.strftime("%Y-%m-%d"),
            total_prospects,
            emails_sent,
            replies,
            response_rate,
            0,  # Clients signés (à remplir manuellement)
            "À définir",  # Revenus
            top_cities_str
        ]
        
        for col_num, value in enumerate(data, 1):
            ws.cell(row=next_row, column=col_num, value=value)
        
        wb.save(self.report_file)
        
        print(f"\n{'='*60}")
        print(f"📊 RAPPORT HEBDOMADAIRE - Semaine du {week_start.strftime('%d/%m/%Y')}")
        print(f"{'='*60}")
        print(f"🎯 Total prospects: {total_prospects}")
        print(f"📧 Emails envoyés: {emails_sent}")
        print(f"💬 Réponses: {replies}")
        print(f"📈 Taux de réponse: {response_rate}")
        print(f"🏆 Top 3 villes: {top_cities_str}")
        print(f"{'='*60}\n")
        
        return data
    
    def generate_monthly_report(self):
        """Génère le rapport mensuel"""
        today = datetime.now().date()
        month_start = today.replace(day=1)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Stats du mois
        cursor.execute("""
            SELECT COUNT(*) FROM prospects 
            WHERE DATE(created_at) >= ?
        """, (month_start,))
        total_prospects = cursor.fetchone()[0]
        
        cursor.execute("""
            SELECT COUNT(*) FROM email_campaigns 
            WHERE DATE(sent_at) >= ?
        """, (month_start,))
        emails_sent = cursor.fetchone()[0]
        
        cursor.execute("""
            SELECT COUNT(*) FROM email_campaigns 
            WHERE DATE(sent_at) >= ? AND replied = 1
        """, (month_start,))
        replies = cursor.fetchone()[0]
        
        response_rate = f"{(replies/emails_sent*100):.1f}%" if emails_sent > 0 else "0%"
        
        # Départements couverts
        cursor.execute("""
            SELECT DISTINCT SUBSTR(postal_code, 1, 2) as dept 
            FROM prospects 
            WHERE DATE(created_at) >= ?
            ORDER BY dept
        """, (month_start,))
        depts = [row[0] for row in cursor.fetchall()]
        depts_str = ', '.join(depts)
        
        # Nombre de villes
        cursor.execute("""
            SELECT COUNT(DISTINCT city) FROM prospects 
            WHERE DATE(created_at) >= ?
        """, (month_start,))
        cities_count = cursor.fetchone()[0]
        
        # Meilleur type de commerce
        cursor.execute("""
            SELECT business_type, COUNT(*) as count FROM prospects 
            WHERE DATE(created_at) >= ?
            GROUP BY business_type
            ORDER BY count DESC
            LIMIT 1
        """, (month_start,))
        top_type = cursor.fetchone()
        top_type_str = f"{top_type[0]} ({top_type[1]})" if top_type else "N/A"
        
        conn.close()
        
        # Ajoute au fichier Excel
        wb = openpyxl.load_workbook(self.report_file)
        ws = wb['Rapports Mensuels']
        
        next_row = ws.max_row + 1
        
        data = [
            month_start.strftime("%Y-%m"),
            total_prospects,
            emails_sent,
            replies,
            response_rate,
            0,  # Clients signés
            "À définir",  # Revenus
            depts_str,
            cities_count,
            top_type_str
        ]
        
        for col_num, value in enumerate(data, 1):
            ws.cell(row=next_row, column=col_num, value=value)
        
        wb.save(self.report_file)
        
        print(f"\n{'='*60}")
        print(f"📊 RAPPORT MENSUEL - {month_start.strftime('%B %Y')}")
        print(f"{'='*60}")
        print(f"🎯 Total prospects: {total_prospects}")
        print(f"📧 Emails envoyés: {emails_sent}")
        print(f"💬 Réponses: {replies}")
        print(f"📈 Taux de réponse: {response_rate}")
        print(f"🗺️  Départements: {depts_str}")
        print(f"🏙️  Villes prospectées: {cities_count}")
        print(f"🏆 Meilleur type: {top_type_str}")
        print(f"{'='*60}\n")
        
        return data
    
    def update_dashboard(self):
        """Met à jour le dashboard global"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Métriques globales
        cursor.execute("SELECT COUNT(*) FROM prospects")
        total_prospects = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM email_campaigns")
        total_emails = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM email_campaigns WHERE replied = 1")
        total_replies = cursor.fetchone()[0]
        
        avg_rate = f"{(total_replies/total_emails*100):.1f}%" if total_emails > 0 else "0%"
        
        conn.close()
        
        # Met à jour le dashboard
        wb = openpyxl.load_workbook(self.report_file)
        ws = wb['Dashboard']
        
        ws['B4'] = total_prospects
        ws['B5'] = total_emails
        ws['B6'] = total_replies
        ws['B7'] = avg_rate
        ws['B8'] = "À remplir manuellement"
        ws['B9'] = "À remplir manuellement"
        
        wb.save(self.report_file)
    
    def run_daily_update(self):
        """Exécute la mise à jour quotidienne complète"""
        print("\n🤖 MISE À JOUR QUOTIDIENNE AUTOMATIQUE")
        print("="*60)
        
        # 1. Met à jour la liste des prospects
        self.update_prospects_data()
        
        # 2. Génère le rapport quotidien
        self.generate_daily_report()
        
        # 3. Met à jour le dashboard
        self.update_dashboard()
        
        # 4. Si dimanche, génère le rapport hebdomadaire
        if datetime.now().weekday() == 6:  # Dimanche
            print("\n📅 C'est dimanche ! Génération du rapport hebdomadaire...")
            self.generate_weekly_report()
        
        # 5. Si dernier jour du mois, génère le rapport mensuel
        tomorrow = datetime.now().date() + timedelta(days=1)
        if tomorrow.day == 1:
            print("\n📅 Fin de mois ! Génération du rapport mensuel...")
            self.generate_monthly_report()
        
        print(f"\n✅ Mise à jour terminée!")
        print(f"📂 Fichier: {self.report_file}\n")


if __name__ == "__main__":
    # Test du système de reporting
    reporter = AutoReporter()
    
    # Mise à jour complète
    reporter.run_daily_update()
