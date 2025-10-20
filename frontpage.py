from PySide6.QtWidgets import QMainWindow, QTableWidget, QTableWidgetItem, QMenu, QWidget, QHBoxLayout, QVBoxLayout, QPushButton, QMessageBox, QLabel, QFileDialog, QComboBox, QDialog, QGroupBox, QTextEdit, QHeaderView
from ui_index import Ui_MainWindow, QIcon
import sqlite3
from PySide6.QtCore import Qt, QDateTime, QDate, QTimer
from PySide6.QtGui import QColor
import cv2
import numpy as np
import tensorflow as tf
from main import ModernLogin      
from tensorflow.keras.models import load_model
import tempfile
import os
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
import sys
import io
from fpdf import FPDF
import pandas as pd
from datetime import datetime
import scipy.ndimage as ndi
from skimage.restoration import denoise_nl_means, estimate_sigma
from packaging import version
from skimage import __version__ as skimage_version
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')
from PySide6.QtWidgets import QSlider, QSizePolicy            # NEW
from PySide6.QtGui     import QPixmap, QImage                 # NEW
import cv2, numpy as np, matplotlib  
from matplotlib import cm          # NEW – for colour maps
                         # NEW
matplotlib.use("Agg")                                         # NEW
from pathlib import Path
from PySide6.QtWidgets import QSizePolicy 
from PySide6.QtGui import QIcon, QTextOption
from PySide6.QtWidgets import QPushButton, QDialog, QLabel, QVBoxLayout

class MysideBar(QMainWindow, Ui_MainWindow):
    def __init__(self, role):
        super().__init__()
        self.setupUi(self)
        self.help_btn = QPushButton(self.header_widget)   # keep it on the title bar
        self.help_btn.setFlat(True)
        self.help_btn.setFixedSize(30, 30)
        self.help_btn.setCursor(Qt.PointingHandCursor)
        self.help_btn.setToolTip("Terminology help")

        # ----- icon fallback -----------
        help_icon = QIcon.fromTheme("help-about")
        if help_icon.isNull():              # no theme icon?  use plain text
            self.help_btn.setText("?")
            self.help_btn.setStyleSheet("""
                QPushButton { font-weight:bold; font-size:15px; background:transparent;
                            border:none; border-radius:15px; }
                QPushButton:hover { background:rgba(0,0,0,0.08); }
            """)
        else:                                # theme icon found → use it
            self.help_btn.setIcon(help_icon)
            self.help_btn.setStyleSheet("""
                QPushButton { background:transparent; border:none; border-radius:15px; }
                QPushButton:hover { background:rgba(0,0,0,0.08); }
            """)

        self.help_btn.clicked.connect(self.show_help_dialog)

        # ---------- add it **two places** before the spacer ---------------
        # Layout order is:  horizontalLayout_4  –  (button strip)  –  spacer  –  profile box
        # So we insert at (count()-2) which is immediately before the spacer:
        index_after_spacer = self.horizontalLayout_5.indexOf(self.horizontalSpacer_3) + 1
        self.horizontalLayout_5.insertWidget(index_after_spacer, self.help_btn)
        # ---------------------------------------------------------------
        dropdown_layout = self.students_dropdown.layout()   # grabs that exact layout
        dropdown_layout.setContentsMargins(0, 0, 0, 0)
        dropdown_layout.setSpacing(0)
                # in frontpage.py  (inside MysideBar.__init__ *after* self.setupUi(self) )
        try:                    # disconnect the auto-wired slots
            self.signout_1.toggled.disconnect()
            self.signout_2.toggled.disconnect()
        except TypeError:
            pass                # nothing was connected yet

        self.signout_1.clicked.connect(self.logout)
        self.signout_2.clicked.connect(self.logout)

        self.setWindowTitle("SideBar menu")
        self.role = role 
        self.setup_role_based_ui()
        self.setStyleSheet("""
            QComboBox QAbstractItemView {
                selection-background-color: #0078d7;
                selection-color: white;
            }
        """)

        # Hide Widget Menu
        self.icon_only_widget.setHidden(True)

        # Hide Dropdowns
        self.students_dropdown.setHidden(True)

        # Connect buttons to switch to different pages
        self.dashboard_1.clicked.connect(self.switch_to_dashboard_page)
        self.dashboard_2.clicked.connect(self.switch_to_dashboard_page)

        self.institution_1.clicked.connect(self.switch_to_teachersinfo_page)
        self.institution_2.clicked.connect(self.switch_to_teachersinfo_page)

        self.students_1.clicked.connect(self.switch_to_studentsinfo_page)
        self.student_info.clicked.connect(self.switch_to_isntutuion_page)
        self.student_pay.clicked.connect(self.show_patient_history_dialog)
        self.student_trans.clicked.connect(self.show_predict_dialog)
        


        #  Connect to SQLite
        self.create_connection()

        # Create patients Alzheimer table
        self.create_patient_ad_table()

        # Load patient alzheimer information to  QTable 
        self.load_patient_ad_info()
        self.gender_comboBox_table.currentIndexChanged.connect(self.reload_patientalzheimer_tabledata)
        self.search__table.textChanged.connect(self.search_barrecherche_patientalzheimer)

        # Control Columns width 
        self.patient_info_table.setColumnWidth(0,30)
        self.patient_info_table.setColumnWidth(1,110)
        self.patient_info_table.setColumnWidth(2,120)
        self.patient_info_table.setColumnWidth(3,70)
        self.patient_info_table.setColumnWidth(4,90)
        self.patient_info_table.setColumnWidth(5,120)
        self.patient_info_table.setColumnWidth(6,95)
        self.patient_info_table.setColumnWidth(7,30)
        self.patient_info_table.setColumnWidth(8,100)
        self.patient_info_table.setColumnWidth(9,150)



         # Control Columns width 
        self.patient_info_table_doctors.setColumnWidth(0,30)
        self.patient_info_table_doctors.setColumnWidth(1,110)
        self.patient_info_table_doctors.setColumnWidth(2,120)
        self.patient_info_table_doctors.setColumnWidth(3,120)
        self.patient_info_table_doctors.setColumnWidth(4,120)
        self.patient_info_table_doctors.setColumnWidth(5,135)
        self.patient_info_table_doctors.setColumnWidth(6,135)
        self.patient_info_table_doctors.setColumnWidth(7,150)

        # Open add patient alzheimer dialog 
        self.save_patient_table.clicked.connect(self.open_addpatient_ad_dialog)

        # Appeler la fonction pour rendre la table initiale des patients
        self.render_initial_patient_table()

        # Apply pointer cursor to all buttons in the layout
        self.apply_cursor_for_buttons()


        # Connect save doctor button
        self.save_patient_table_doctors.clicked.connect(self.open_add_doctor_dialog)

        # Load doctor information to QTable
        self.load_doctor_info()

        # Connect search functionality for doctors
        self.search__table_doctors.textChanged.connect(self.search_doctors_table)

        self.gender_comboBox_table_doctors.currentIndexChanged.connect(self.filter_doctors_by_specialty)

        self.export_excel_doctors.clicked.connect(self.export_doctors_to_excel)
        self.export_pdf_doctors.clicked.connect(self.export_doctors_to_pdf)

        # Connecter les boutons d'export
        self.export_excel.clicked.connect(self.export_patients_to_csv)
        self.export_pdf.clicked.connect(self.export_patients_to_pdf)
    def show_help_dialog(self):
        # Re-use an existing dialog if it’s already open
        if hasattr(self, "_help_dlg") and self._help_dlg.isVisible():
            self._help_dlg.raise_()
            self._help_dlg.activateWindow()
            return

        self._help_dlg = QDialog(self, windowTitle="Glossary")
        self._help_dlg.setWindowFlag(Qt.WindowType.Tool)
        self._help_dlg.setFixedSize(280, 160)

        text = (
            "<b>AD</b> : Alzheimer’s Disease<br>"
            "<b>MCI</b> : Mild Cognitive Impairment<br>"
            "<b>PD</b> : Parkinson’s Disease<br>"
            # add more terms as needed …
        )

        label = QLabel(text, wordWrap=True, alignment=Qt.AlignTop)
        label.setTextFormat(Qt.TextFormat.RichText)
        label.setContentsMargins(10, 10, 10, 10)

        vbox = QVBoxLayout(self._help_dlg)
        vbox.addWidget(label)

        self._help_dlg.show()

    def logout(self):
        # --- close any long-lived DB connection ---
        try:
            self.mydb.close()
        except AttributeError:
            pass   # no persistent connection in use

        # --- now return to the login window ---
        self.close()
        self.login_dlg = ModernLogin()
        self.login_dlg.show()
  
    def export_patients_to_csv(self):
        try:
            # Récupérer les données de la table
            data = []
            headers = []
            
            # Récupérer les en-têtes (en excluant la dernière colonne d'actions)
            for col in range(self.patient_info_table.columnCount() - 1):
                header = self.patient_info_table.horizontalHeaderItem(col).text()
                headers.append(header)
            
            # Récupérer les données
            for row in range(self.patient_info_table.rowCount()):
                row_data = []
                for col in range(self.patient_info_table.columnCount() - 1):
                    item = self.patient_info_table.item(row, col)
                    row_data.append(item.text() if item else "")
                data.append(row_data)
            
            # Créer un DataFrame pandas
            df = pd.DataFrame(data, columns=headers)
            
            # Demander où sauvegarder le fichier
            file_path, _ = QFileDialog.getSaveFileName(
                self, 
                "Export patients to CSV", 
                f"patients_{datetime.now().strftime('%Y%m%d')}.csv", 
                "Fichiers CSV (*.csv);;Tous les fichiers (*)"
            )
            
            if file_path:
                # S'assurer que l'extension est correcte
                if not file_path.endswith('.csv'):
                    file_path += '.csv'
                
                # Exporter vers CSV avec séparateur point-virgule et encodage UTF-8
                df.to_csv(file_path, index=False, sep=';', encoding='utf-8-sig')
                QMessageBox.information(self, "Succès", f"Export CSV réussi:\n{file_path}")
                
        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Erreur lors de l'export CSV:\n{str(e)}")

    def export_patients_to_pdf(self):
        try:
            # Créer un PDF en mode paysage pour plus d'espace
            pdf = FPDF(orientation='L', unit='mm', format='A4')
            pdf.add_page()
            pdf.set_auto_page_break(auto=True, margin=15)
            pdf.set_margins(left=10, top=10, right=10)
            
            # Titre avec date
            pdf.set_font("Arial", 'B', 14)
            pdf.cell(0, 10, "Patient List", ln=1, align='C')
            pdf.set_font("Arial", '', 10)
            pdf.cell(0, 10, f"Export of {datetime.now().strftime('%d/%m/%Y %H:%M')}", ln=1, align='C')
            pdf.ln(5)
            
            # Récupérer les en-têtes
            headers = []
            for col in range(self.patient_info_table.columnCount() - 1):
                header = self.patient_info_table.horizontalHeaderItem(col).text()
                headers.append(header)
            
            # Calculer les largeurs de colonnes dynamiquement
            num_cols = len(headers)
            page_width = 277  # Largeur utilisable en mode paysage A4 (297 - marges)
            base_width = page_width / num_cols  # Largeur de base égale
            
            # Ajuster certaines colonnes si nécessaire
            col_widths = []
            for i, header in enumerate(headers):
                if i in [0, 6, 7]:  # Colonnes courtes (ID, Age, etc.)
                    col_widths.append(max(15, len(header) * 2))
                elif i in [1, 2, 5]:  # Colonnes longues (Noms, emails, etc.)
                    col_widths.append(max(30, len(header) * 2))
                else:
                    col_widths.append(base_width)
            
            # Normaliser les largeurs
            total_width = sum(col_widths)
            ratio = page_width / total_width
            col_widths = [w * ratio for w in col_widths]
            
            # En-têtes du tableau
            pdf.set_fill_color(200, 220, 255)
            pdf.set_font("Arial", 'B', 10)
            for i, header in enumerate(headers):
                pdf.cell(col_widths[i], 8, header, border=1, align='C', fill=True)
            pdf.ln()
            
            # Données du tableau
            pdf.set_font("Arial", size=9)
            fill = False
            
            for row in range(self.patient_info_table.rowCount()):
                # Vérifier si on a besoin d'une nouvelle page
                if pdf.get_y() > 180:
                    pdf.add_page()
                    # Réafficher les en-têtes
                    pdf.set_fill_color(200, 220, 255)
                    pdf.set_font("Arial", 'B', 10)
                    for i, header in enumerate(headers):
                        pdf.cell(col_widths[i], 8, header, border=1, align='C', fill=True)
                    pdf.ln()
                    pdf.set_font("Arial", size=9)
                    fill = False
                
                # Déterminer la hauteur maximale nécessaire pour cette ligne
                max_lines = 1
                cell_data = []
                
                # Première passe pour déterminer la hauteur nécessaire
                for col in range(self.patient_info_table.columnCount() - 1):
                    item = self.patient_info_table.item(row, col)
                    text = item.text() if item else ""
                    cell_data.append(text)
                    
                    # Calculer le nombre de lignes nécessaires
                    chars_per_line = int(col_widths[col] / 2)  # ~2mm par caractère
                    if text:
                        words = text.split()
                        lines = 1
                        current_line_len = 0
                        for word in words:
                            word_len = len(word)
                            if current_line_len + word_len + (1 if current_line_len > 0 else 0) > chars_per_line:
                                lines += 1
                                current_line_len = word_len
                            else:
                                current_line_len += word_len + (1 if current_line_len > 0 else 0)
                        if lines > max_lines:
                            max_lines = lines
                
                # Hauteur de ligne basée sur le contenu le plus long
                line_height = 6 * max_lines
                
                # Alternance de couleur de fond
                if fill:
                    pdf.set_fill_color(240, 240, 240)
                else:
                    pdf.set_fill_color(255, 255, 255)
                
                # Second pass: draw all cells in the row with the same height
                y_before = pdf.get_y()
                x_start = pdf.get_x()

                for col, text in enumerate(cell_data):
                    x = pdf.get_x()
                    y = pdf.get_y()

                    # Draw the cell content
                    pdf.multi_cell(
                        col_widths[col], 6, text, border=0, align='L', fill=fill
                    )

                    # Move back to the top of the next cell
                    pdf.set_xy(x + col_widths[col], y)

                # Draw the cell borders manually
                pdf.set_xy(x_start, y_before)
                for col in range(len(cell_data)):
                    pdf.rect(x_start, y_before, col_widths[col], line_height)
                    x_start += col_widths[col]

                pdf.ln(line_height)

                fill = not fill
            
            # Demander où sauvegarder le fichier
            file_path, _ = QFileDialog.getSaveFileName(
                self, 
                "Export patients to PDF", 
                f"patients_{datetime.now().strftime('%Y%m%d')}.pdf", 
                "PDF files (*.pdf);;All files (*)"
            )
            
            if file_path:
                if not file_path.endswith('.pdf'):
                    file_path += '.pdf'
                pdf.output(file_path)
                QMessageBox.information(self, "Success", f"Successful export to PDF:\n{file_path}")
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error during export to PDF:\n{str(e)}")
            
    def export_doctors_to_excel(self):
        try:
            # Récupérer les données de la table
            data = []
            headers = []
            
            # Récupérer les en-têtes
            for col in range(self.patient_info_table_doctors.columnCount() - 1):  # -1 pour exclure la colonne d'actions
                header = self.patient_info_table_doctors.horizontalHeaderItem(col).text()
                headers.append(header)
            
            # Récupérer les données
            for row in range(self.patient_info_table_doctors.rowCount()):
                row_data = []
                for col in range(self.patient_info_table_doctors.columnCount() - 1):  # Exclure la colonne d'actions
                    item = self.patient_info_table_doctors.item(row, col)
                    row_data.append(item.text() if item else "")
                data.append(row_data)
            
            # Créer un DataFrame pandas
            df = pd.DataFrame(data, columns=headers)
            
            # Demander où sauvegarder le fichier
            file_path, _ = QFileDialog.getSaveFileName(
                self, 
                "Export to Excel", 
                "", 
                "Excel File (*.xlsx);;Tous les fichiers (*)"
            )
            
            if file_path:
                # S'assurer que l'extension est correcte
                if not file_path.endswith('.xlsx'):
                    file_path += '.xlsx'
                
                # Exporter vers Excel
                df.to_excel(file_path, index=False)
                QMessageBox.information(self, "Succes", "Successful export to Excel")
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error during export to Excel: {str(e)}")

    def export_doctors_to_pdf(self):
        try:
            # Créer un PDF
            pdf = FPDF(orientation='L')  # Paysage pour mieux accommoder les tables
            pdf.add_page()
            pdf.set_font("Arial", size=10)
            
            # Titre
            pdf.set_font("Arial", 'B', 16)
            pdf.cell(0, 10, "Liste des Médecins", ln=1, align='C')
            pdf.ln(10)
            
            # Récupérer les données
            headers = []
            for col in range(self.patient_info_table_doctors.columnCount() - 1):
                header = self.patient_info_table_doctors.horizontalHeaderItem(col).text()
                headers.append(header)
            
            # Largeurs des colonnes
            col_widths = [40, 40, 50, 40, 40, 40, 40]
            
            # En-têtes du tableau
            pdf.set_font("Arial", 'B', 10)
            for i, header in enumerate(headers):
                pdf.cell(col_widths[i], 10, header, border=1)
            pdf.ln()
            
            # Données du tableau
            pdf.set_font("Arial", size=10)
            for row in range(self.patient_info_table_doctors.rowCount()):
                for col in range(self.patient_info_table_doctors.columnCount() - 1):
                    item = self.patient_info_table_doctors.item(row, col)
                    text = item.text() if item else ""
                    pdf.cell(col_widths[col], 10, text, border=1)
                pdf.ln()
            
            # Demander où sauvegarder le fichier
            file_path, _ = QFileDialog.getSaveFileName(
                self, 
                "Export to PDF", 
                "", 
                "PDF file (*.pdf);;All files (*)"
            )
            
            if file_path:
                # S'assurer que l'extension est correcte
                if not file_path.endswith('.pdf'):
                    file_path += '.pdf'
                
                # Sauvegarder le PDF
                pdf.output(file_path)
                QMessageBox.information(self, "Success", "PDF exported successfully")
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error while exporting PDF: {str(e)}")

    def switch_to_dashboard_page(self):
        dialog = DashboardDialog(self)
        dialog.exec()

    def setup_role_based_ui(self):
            """Configure UI elements based on user role"""
            if self.role == "radiologue":
                # Limited features for doctors
                self.institution_2.setVisible(False)

            if self.role == "admin":
                # Limited features for doctors
                self.dashboard_2.setVisible(False)
                self.students_2.setVisible(False)    

    def show_patient_history_dialog(self):
        dialog = PatientHistoryDialog(self)
        dialog.exec()

    def show_predict_dialog(self):
        dialog = PredictPathologyDialog(self)
        dialog.exec()

    def filter_doctors_by_specialty(self):
        """Filter doctors table based on selected specialty"""
        selected_specialty = self.gender_comboBox_table_doctors.currentText()
        self.patient_info_table_doctors.setRowCount(0)

        try:
            connection = sqlite3.connect("my_mri.db")
            cursor = connection.cursor()

            # Base query
            query = """
                SELECT doctor_id, name, email, adress, specialty, phone, department
                FROM doctors
            """
            
            # Add WHERE clause if a specific specialty is selected
            params = []
            if selected_specialty and selected_specialty != "Select Specialty":
                query += " WHERE specialty = ?"
                params.append(selected_specialty)
            
            cursor.execute(query, params)
            results = cursor.fetchall()

            # Populate the table with filtered data
            for row_index, row_data in enumerate(results):
                self.patient_info_table_doctors.insertRow(row_index)
                for col_index, cell_data in enumerate(row_data):
                    item = QTableWidgetItem(str(cell_data))
                    self.patient_info_table_doctors.setItem(row_index, col_index, item)

                # Add action buttons
                double_button_widget = DoubleButtonWidgetDoctor(row_index, row_data, self)
                self.patient_info_table_doctors.setCellWidget(row_index, 7, double_button_widget)
                self.patient_info_table_doctors.setRowHeight(row_index, 40)

        except Exception as e:
            print(f"Error filtering doctors by specialty: {e}")
            QMessageBox.critical(self, "Error", f"Error filtering doctors: {str(e)}")
        finally:
            connection.close()


    def search_doctors_table(self):
        search_query = self.search__table_doctors.text().lower()
        self.patient_info_table_doctors.setRowCount(0)

        try:
            connection = sqlite3.connect("my_mri.db")
            cursor = connection.cursor()

            sql_query = """
                SELECT doctor_id, name, email, adress, specialty, phone, department
                FROM doctors
                WHERE 
                    LOWER(name) LIKE ? OR
                    LOWER(email) LIKE ? OR
                    LOWER(adress) LIKE ? OR
                    LOWER(specialty) LIKE ? OR
                    LOWER(phone) LIKE ? OR
                    LOWER(department) LIKE ?
            """
            
            wildcard_query = f"%{search_query}%"
            params = [wildcard_query] * 6
            cursor.execute(sql_query, params)
            results = cursor.fetchall()

            for row_index, row_data in enumerate(results):
                self.patient_info_table_doctors.insertRow(row_index)
                for col_index, cell_data in enumerate(row_data):
                    item = QTableWidgetItem(str(cell_data))
                    self.patient_info_table_doctors.setItem(row_index, col_index, item)
                
                double_button_widget = DoubleButtonWidgetDoctor(row_index, row_data, self)
                self.patient_info_table_doctors.setCellWidget(row_index, 7, double_button_widget)
                self.patient_info_table_doctors.setRowHeight(row_index, 40)

        except Exception as e:
            print(f"Error during doctor search: {e}")
        finally:
            connection.close()


    def open_add_doctor_dialog(self):
        from add_doctors import Add_doctor  
        add_doctor_dialog = Add_doctor(self)
        add_doctor_dialog.save_doctor.clicked.connect(lambda: self.save_new_doctor(add_doctor_dialog))
        add_doctor_dialog.cancel_btn_doctor.clicked.connect(add_doctor_dialog.reject)
        add_doctor_dialog.exec()
        
    def save_new_doctor(self, dialog):
        """Handle saving a new doctor to the database"""
        try:
            # Get values from dialog
            name = dialog.name_lineEdit_doctor.text().strip()
            email = dialog.email_lineEdit_doctor.text().strip()
            address = dialog.adress_lineEdit_doctor.text().strip()
            specialty = dialog.speciality_lineEdit_doctor.text().strip()
            phone = dialog.phone_lineEdit_doctor.text().strip()
            department = dialog.departement_lineEdit_doctor.text().strip()
            
            
            connection = sqlite3.connect("my_mri.db")
            cursor = connection.cursor()
            
            # Check if email already exists
            cursor.execute("SELECT doctor_id FROM doctors WHERE email = ?", (email,))
            
            # Insert query
            insert_query = """
                INSERT INTO doctors (name, email, adress, specialty, phone, department)
                VALUES (?, ?, ?, ?, ?, ?)
            """
            
            cursor.execute(insert_query, (name, email, address, specialty, phone, department))
            connection.commit()
            connection.close()
            
            # Refresh the table
            self.load_doctor_info()
            
            # Close the dialog
            dialog.accept()
            
        except Exception as e:
            print(f"Error adding doctor: {e}")
            QMessageBox.critical(dialog, "Error", f"Error adding doctor: {str(e)}")
            if 'connection' in locals():
                connection.close()        


    def load_doctor_info(self):
        # Clear existing data in the table
        self.patient_info_table_doctors.setRowCount(0)

        try:
            connection = sqlite3.connect("my_mri.db")
            cursor = connection.cursor()

            # Query to get all doctors
            sql_query = """
                SELECT doctor_id, name, email, adress, phone, specialty,  department
                FROM doctors
            """
            
            cursor.execute(sql_query)
            results = cursor.fetchall()

            # Populate the table with doctor data
            for row_index, row_data in enumerate(results):
                self.patient_info_table_doctors.insertRow(row_index)
                for col_index, cell_data in enumerate(row_data):
                    item = QTableWidgetItem(str(cell_data))
                    self.patient_info_table_doctors.setItem(row_index, col_index, item)

                # Add action buttons
                double_button_widget = DoubleButtonWidgetDoctor(row_index, row_data, self)
                self.patient_info_table_doctors.setCellWidget(row_index, 7, double_button_widget)
                self.patient_info_table_doctors.setRowHeight(row_index, 40)

        except Exception as e:
            print(f"Error loading doctor info: {e}")
        finally:
            connection.close()

    # Methods to switch between pages

    def switch_to_isntutuion_page(self):
        self.stackedWidget.setCurrentIndex(1)

    def switch_to_studentsinfo_page(self):
        self.stackedWidget.setCurrentIndex(2)

    def switch_to_studentpay_page(self):
        self.stackedWidget.setCurrentIndex(3)

    def switch_to_studenttrans_page(self):
        self.stackedWidget.setCurrentIndex(4)

    def switch_to_teachersinfo_page(self):
        self.stackedWidget.setCurrentIndex(5)

    def switch_to_teacherspay_page(self):
        self.stackedWidget.setCurrentIndex(6)

    def switch_to_teacherstrans_page(self):
        self.stackedWidget.setCurrentIndex(7)

    # CREATE DATABASE CONNECTION (SQLite)
    def create_connection(self):
        self.mydb = sqlite3.connect("my_mri.db")
        return self.mydb

    # Create Patient table (adapté pour SQLite)
    def create_patient_ad_table(self):
        connection = self.create_connection()
        cursor = connection.cursor()

        create_patient_table_query = """
            CREATE TABLE IF NOT EXISTS patient_ad(
                patient_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                email TEXT,
                gender TEXT,
                dateofbirth TEXT,
                lastvisit TEXT,
                phone TEXT,
                age INTEGER,
                pathology TEXT,
                imagery TEXT
            )
        """

        cursor.execute(create_patient_table_query)

        create_doctor_table_query = """
            CREATE TABLE IF NOT EXISTS doctors (
                doctor_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                email TEXT,
                adress TEXT,
                specialty TEXT,
                phone TEXT,
                department TEXT
            )
        """

        cursor.execute(create_doctor_table_query)
        create_userquery = """
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT,
                password TEXT,
                role TEXT
            )
        """

        cursor.execute(create_userquery)
        connection.commit()
        connection.close()


    def render_initial_patient_table(self):
        # Efface les anciennes lignes de la table
        self.patient_info_table.setRowCount(0)

        try:
            # Créer la connexion à la base de données
            connection = self.create_connection()
            cursor = connection.cursor()

            # Requête SQL pour obtenir les données des patients
            sql_query = """
                SELECT patient_id, name, email, gender, dateofbirth, lastvisit, phone, age , pathology
                FROM patient_ad
            """
            
            # Exécution de la requête
            cursor.execute(sql_query)
            results = cursor.fetchall()

            # Remplir la table avec les données des patients
            for row_index, row_data in enumerate(results):
                self.patient_info_table.insertRow(row_index)
                for col_index, cell_data in enumerate(row_data):
                    item = QTableWidgetItem(str(cell_data))
                    self.patient_info_table.setItem(row_index, col_index, item)

                # Ajouter un widget personnalisé pour chaque ligne (par exemple, des boutons)
                double_button_widget = DoubleButtonWidgetPatient_AD(row_index, row_data, self)
                self.patient_info_table.setCellWidget(row_index, 9, double_button_widget)

                # Ajuster la hauteur des lignes
                self.patient_info_table.setRowHeight(row_index, 40)

        except Exception as e:
            print(f"Erreur lors du rendu initial de la table : {e}")
        finally:
            # Fermer la connexion et le curseur
            connection.close()    


    #Open dialog for inserting new patient alzheimer 

    def open_addpatient_ad_dialog(self):
        from ui_patientdialog import Ui_Dialog

        addpatient_ad_dialog = Ui_Dialog(self)
        if addpatient_ad_dialog.exec() == Ui_Dialog.Accepted:  
            self.load_patient_ad_info()  
                
            
    def reload_patientalzheimer_tabledata(self) : 
        # this method is called to reload the table data
        self.load_patient_ad_info()        

    # Load Patients alzheimer informations to Qtable

    def load_patient_ad_info(self) : 
        # Clear existing data in the table 
        self.patient_info_table.setRowCount(0)

        #fetch data based on the selected gender from the search in the combo boxes 
        selected_gender = self.gender_comboBox_table.currentText()
        data = self.get_data_from_table(selected_gender)

        # Populate the table with the filtered data

        for row_index, row_data in enumerate(data) :
            self.patient_info_table.insertRow(row_index)
            for col_index, cell_data in enumerate(row_data) :
                item = QTableWidgetItem(str(cell_data))
                self.patient_info_table.setItem(row_index, col_index, item)

                # Create a custom widget with two buttons lined up horizontaly for the actions
                double_button_widget = DoubleButtonWidgetPatient_AD(row_index, row_data, self) 

                # Set this cutson widget with two buttons as the cell widget for the actions column
                self.patient_info_table.setCellWidget(row_index, 9, double_button_widget)
                self.patient_info_table.setRowHeight(row_index, 40)


    def get_data_from_table(self, filter_gender):
        connection = self.create_connection()
        cursor = connection.cursor()

        # Base query
        query = """
            SELECT patient_id, name, email, gender, dateofbirth, lastvisit, phone, age, pathology
            FROM patient_ad
        """
        
        # Add WHERE clause if a specific gender is selected (not "Select Gender")
        params = []
        if filter_gender and filter_gender != "Select Gender":
            query += " WHERE gender = ?"
            params.append(filter_gender)
        
        cursor.execute(query, params)
        data = cursor.fetchall()

        connection.close()
        return data
    
    def search_barrecherche_patientalzheimer(self):
        self.patient_info_table.setRowCount(0)
        search_query = self.search__table.text()

        try:
            connection = self.create_connection()
            cursor = connection.cursor()

            sql_query = """
                SELECT patient_id, name, email, gender, dateofbirth, lastvisit, phone, age, pathology 
                FROM patient_ad 
                WHERE 
                    LOWER(CAST(name AS TEXT)) LIKE ? OR
                    LOWER(CAST(email AS TEXT)) LIKE ? OR
                    LOWER(CAST(gender AS TEXT)) LIKE ? OR
                    LOWER(CAST(dateofbirth AS TEXT)) LIKE ? OR
                    LOWER(CAST(lastvisit AS TEXT)) LIKE ? OR
                    LOWER(CAST(phone AS TEXT)) LIKE ? OR
                    LOWER(CAST(age AS TEXT)) LIKE ? OR
                    LOWER(CAST(pathology AS TEXT)) LIKE ?
            """
            wildcard_query = f"%{search_query.lower()}%"
            params = [wildcard_query] * 8
            cursor.execute(sql_query, params)
            results = cursor.fetchall()

            for row_index, row_data in enumerate(results):
                self.patient_info_table.insertRow(row_index)
                for col_index, cell_data in enumerate(row_data):
                    item = QTableWidgetItem(str(cell_data))
                    self.patient_info_table.setItem(row_index, col_index, item)
                double_button_widget = DoubleButtonWidgetPatient_AD(row_index, row_data, self)
                self.patient_info_table.setCellWidget(row_index, 9, double_button_widget)
                self.patient_info_table.setRowHeight(row_index, 40)

        except Exception as e:
            print(f"Error during search: {e}")
        finally:
            connection.close()


    def set_pointer_cursor_for_specific_buttons(self):
        # Define the list of buttons
        buttons = [
            self.save_patient_table,
            self.export_excel,
            self.export_pdf
        ]
        
        # Iterate through each button in the list
        for button in buttons:
            # Set the pointer cursor
            button.setCursor(Qt.PointingHandCursor)


    def apply_cursor_for_buttons(self):
        # This method applies pointer cursor and styles to specific buttons
        self.set_pointer_cursor_for_specific_buttons()

    
class DoubleButtonWidgetPatient_AD(QWidget):
    def __init__(self, row_index, row_data, parent_window=None):
        super().__init__()

        # Store the row data and row_index as instance in variables
        self.parent_window = parent_window
        self.row_index = row_index
        self.row_data = row_data

        # Get patient variables from the tuple
        self.patient_name = row_index
        self.patient_id = row_data[0]

        layout = QHBoxLayout(self)

        # Create blue edit button
        self.edit_button = QPushButton("", self)
        self.edit_button.setStyleSheet("""
            background-color: blue;
            border: none;
            border-radius: 5px;
            padding: 0px;
        """)
        self.edit_button.setFixedSize(61,31)

        # Create red delete button
        self.delete_button = QPushButton("", self)
        self.delete_button.setStyleSheet("""
            background-color: red;
            border: none;
            border-radius: 5px;
            padding: 0px;
        """)
        self.delete_button.setFixedSize(61,31)

        # Set icons for the buttons
        icon = QIcon(":/icons/edit.png")
        self.edit_button.setIcon(icon)

        icon2 = QIcon(":/icons/delete.png")
        self.delete_button.setIcon(icon2)

        # Apply cursor style
        self.set_cursor_styles()

        # Set hover and pressed effects
        self.apply_button_styles()

        layout.addWidget(self.edit_button)
        layout.addWidget(self.delete_button)

        self.delete_button.clicked.connect(self.delete_command_record)
        self.edit_button.clicked.connect(self.edit_patient_record)
    
    def edit_patient_record(self):
        from modifi_alzheimer import Modifi_alzheimer
        
        # Create the edit dialog
        edit_dialog = Modifi_alzheimer()
        
        from pathlib import Path
        import shutil, sqlite3
        add_img_btn = QPushButton("Add imagery", edit_dialog)
        add_img_btn.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed) 
        add_img_btn.setCursor(Qt.PointingHandCursor)
        add_img_btn.setStyleSheet(
            "QPushButton {background:#0078d7;color:#fff;border:none;border-radius:8px;"
            "font-weight:bold;font-size:15px;padding:4px 12px}"
            "QPushButton:pressed {padding-left:2px;padding-top:2px}"
        )
        # put it at the leftmost place in the footer layout
        edit_dialog.horizontalLayout_4.insertWidget(0, add_img_btn)

        patient_id = self.row_data[0]          # row_data always starts with ID

        def add_imagery():
            # 1. get patient's imagery folder from DB
            with sqlite3.connect("my_mri.db") as con:
                img_dir = con.execute(
                    "SELECT imagery FROM patient_ad WHERE patient_id = ?", (patient_id,)
                ).fetchone()[0]
            if not img_dir:
                QMessageBox.warning(edit_dialog, "Missing path",
                                    "No imagery folder recorded for this patient.")
                return
            root = Path(img_dir).resolve()
            root.mkdir(parents=True, exist_ok=True)

            # 2. set the filter based on current pathology in the dialog
            kind = edit_dialog.edit_pathology.currentText()
            if kind == "Alzheimer":
                filt = "Images (*.png *.jpg *.jpeg *.dcm)"
            else:                               # Parkinson
                filt = "Volumes (*.npz)"

            files, _ = QFileDialog.getOpenFileNames(
                edit_dialog, "Select imagery files", str(root), filt
            )
            if not files:
                return

            # 3. copy each selected file into the patient's folder
            for src in files:
                shutil.copy2(src, root)

            QMessageBox.information(
                edit_dialog, "Done",
                f"Copied {len(files)} file(s) to\n{root}"
            )

        add_img_btn.clicked.connect(add_imagery)
        # Set the current patient data in the dialog fields
        edit_dialog.name_lineEdit_edit.setText(str(self.row_data[1]))  # name
        edit_dialog.email_lineEdit_edit.setText(str(self.row_data[2]))  # email
        
        # Set gender in combobox
        gender = str(self.row_data[3])
        if gender == "Male":
            edit_dialog.gender_comboBox_edit.setCurrentIndex(0)
        else:
            edit_dialog.gender_comboBox_edit.setCurrentIndex(1)
        
        # Set date of birth (assuming format is YYYY-MM-DD)
        date_of_birth = QDate.fromString(str(self.row_data[4]), "yyyy-MM-dd")
        edit_dialog.dateofbirth_dateEdit_edit.setDate(date_of_birth)
        
        # Set last visit (assuming format is YYYY-MM-DD HH:MM:SS)
        last_visit = QDateTime.fromString(str(self.row_data[5]), "yyyy-MM-dd HH:mm:ss")
        edit_dialog.lastvisite_dateTimeEdit_edit.setDateTime(last_visit)
        
        # Set phone and age
        edit_dialog.phone_lineEdit_edit.setText(str(self.row_data[6]))  # phone
        edit_dialog.age_lineEdit_edit.setText(str(self.row_data[7]))  # age



        # Set gender in combobox
        pathology = str(self.row_data[8])
        if pathology == "Alzheimer":
            edit_dialog.edit_pathology.setCurrentIndex(0)
        else:
            edit_dialog.edit_pathology.setCurrentIndex(1)
        
        # Connect the edit button to update the database
        def update_patient():
            try:
                connection = sqlite3.connect("my_mri.db")
                cursor = connection.cursor()
                
                # Get updated values from dialog
                name = edit_dialog.name_lineEdit_edit.text()
                email = edit_dialog.email_lineEdit_edit.text()
                gender = edit_dialog.gender_comboBox_edit.currentText()
                dateofbirth = edit_dialog.dateofbirth_dateEdit_edit.date().toString("yyyy-MM-dd")
                lastvisit = edit_dialog.lastvisite_dateTimeEdit_edit.dateTime().toString("yyyy-MM-dd HH:mm:ss")
                phone = edit_dialog.phone_lineEdit_edit.text()
                age = edit_dialog.age_lineEdit_edit.text()
                pathology = edit_dialog.edit_pathology.currentText()
                
                # Update query
                update_query = """
                    UPDATE patient_ad 
                    SET name = ?, email = ?, gender = ?, dateofbirth = ?, 
                        lastvisit = ?, phone = ?, age = ?, pathology = ? 
                    WHERE patient_id = ?
                """
                
                cursor.execute(update_query, (name, email, gender, dateofbirth, 
                                            lastvisit, phone, age, pathology, self.patient_id))
                connection.commit()
                connection.close()
                
                # Refresh the table in the parent window
                self.parent_window.load_patient_ad_info()
                
                # Close the dialog
                edit_dialog.close()
                
            except Exception as e:
                print(f"Error updating patient record: {e}")
                QMessageBox.critical(edit_dialog, "Error", f"Error updating patient: {str(e)}")
        
        # Connect the edit button to the update function
        edit_dialog.edit_patient.clicked.connect(update_patient)
        
        # Connect cancel button to close the dialog
        edit_dialog.cancel_btn_edit.clicked.connect(edit_dialog.close)
        
        # Show the dialog
        edit_dialog.exec()
                
               


    def set_cursor_styles(self):
        """This function sets the cursor to pointing hand for both buttons."""
        self.edit_button.setCursor(Qt.PointingHandCursor)  # Set cursor to pointing hand for edit button
        self.delete_button.setCursor(Qt.PointingHandCursor)  # Set cursor to pointing hand for delete button

    def apply_button_styles(self):
        """This function applies hover and pressed effects to both buttons."""
        self.edit_button.setStyleSheet("""
            QPushButton {
                background-color: blue;
                border: none;
                border-radius: 5px;
            }
            QPushButton:pressed {
                padding-left: 2px;
                padding-top: 2px;
            }
        """)

        self.delete_button.setStyleSheet("""
            QPushButton {
                background-color: red;
                border: none;
                border-radius: 5px;
            }
            QPushButton:pressed {
                padding-left: 2px;
                padding-top: 2px;
            }
        """)



    def delete_command_record(self):
        try:
            reply = QMessageBox.question(
                self, 
                'Confirmation',
                'Are you sure you want to delete this order?',
                QMessageBox.Yes | QMessageBox.No, 
                QMessageBox.No
            )
            
            if reply == QMessageBox.Yes:
                connection = sqlite3.connect("my_mri.db")
                connection.execute("PRAGMA foreign_keys = ON")
                cursor = connection.cursor()
                cursor.execute("DELETE FROM patient_ad WHERE patient_id = ?", (self.patient_id,))
                connection.commit()
                connection.close()


                self.parent_window.load_patient_ad_info()

        except Exception as e:
            print(f"Error deleting command record: {e}")
            QMessageBox.critical(self, "Erreur", f"Erreur lors de la suppression: {str(e)}")





class DoubleButtonWidgetDoctor(QWidget):
    def __init__(self, row_index, row_data, parent_window=None):
        super().__init__()
        
        self.parent_window = parent_window
        self.row_index = row_index
        self.row_data = row_data
        self.doctor_id = row_data[0]

        layout = QHBoxLayout(self)

        # Create blue edit button
        self.edit_button = QPushButton("", self)
        self.edit_button.setStyleSheet("""
            background-color: blue;
            border: none;
            border-radius: 5px;
            padding: 0px;
        """)
        self.edit_button.setFixedSize(61,31)

        # Create red delete button
        self.delete_button = QPushButton("", self)
        self.delete_button.setStyleSheet("""
            background-color: red;
            border: none;
            border-radius: 5px;
            padding: 0px;
        """)
        self.delete_button.setFixedSize(61,31)

        # Set icons for the buttons
        icon = QIcon(":/icons/edit.png")
        self.edit_button.setIcon(icon)

        icon2 = QIcon(":/icons/delete.png")
        self.delete_button.setIcon(icon2)

        # Apply cursor style
        self.set_cursor_styles()

        # Set hover and pressed effects
        self.apply_button_styles()

        layout.addWidget(self.edit_button)
        layout.addWidget(self.delete_button)

        self.delete_button.clicked.connect(self.delete_doctor_record)
        self.edit_button.clicked.connect(self.edit_doctor_record)
    
    def edit_doctor_record(self):
        from modifi_doctors import Modify_doctor

        edit_dialog = Modify_doctor()

        # Set current doctor data in the dialog fields
        edit_dialog.name_lineEdit_doctor_edit.setText(str(self.row_data[1]))  # name
        edit_dialog.email_lineEdit_doctor_edit.setText(str(self.row_data[2]))  # email
        edit_dialog.adress_lineEdit_doctor_edit.setText(str(self.row_data[3]))  # address
        edit_dialog.speciality_lineEdit_doctor_edit.setText(str(self.row_data[5]))  # phone
        edit_dialog.phone_lineEdit_doctor_edit.setText(str(self.row_data[4]))  # specialty
        edit_dialog.departement_lineEdit_doctor_edit.setText(str(self.row_data[6]))  # department
        
        def update_doctor():
            try:
                connection = sqlite3.connect("my_mri.db")
                cursor = connection.cursor()
                
                # Get updated values from dialog
                name = edit_dialog.name_lineEdit_doctor_edit.text()
                email = edit_dialog.email_lineEdit_doctor_edit.text()
                address = edit_dialog.adress_lineEdit_doctor_edit.text()
                specialty = edit_dialog.speciality_lineEdit_doctor_edit.text()
                phone = edit_dialog.phone_lineEdit_doctor_edit.text()
                department = edit_dialog.departement_lineEdit_doctor_edit.text()
                
                # Update query
                update_query = """
                    UPDATE doctors 
                    SET name = ?, email = ?, adress = ?, specialty = ?, 
                        phone = ?, department = ? 
                    WHERE doctor_id = ?
                """
                
                cursor.execute(update_query, (name, email, address, specialty, 
                                           phone, department, self.doctor_id))
                connection.commit()
                connection.close()
                
                # Refresh the table in the parent window
                self.parent_window.load_doctor_info()
                
                # Close the dialog
                edit_dialog.close()
                
            except Exception as e:
                print(f"Error updating doctor record: {e}")
                QMessageBox.critical(edit_dialog, "Error", f"Error updating doctor: {str(e)}")
        
        # Connect the edit button to the update function
        edit_dialog.save_doctor_edit.clicked.connect(update_doctor)
        
        # Connect cancel button to close the dialog
        edit_dialog.cancel_btn_doctor_edit.clicked.connect(edit_dialog.close)
        
        # Show the dialog
        edit_dialog.exec()

    def delete_doctor_record(self):
        try:
            reply = QMessageBox.question(
                self, 
                'Confirmation',
                'Are you sure you want to delete this doctor?',
                QMessageBox.Yes | QMessageBox.No, 
                QMessageBox.No
            )
            
            if reply == QMessageBox.Yes:
                connection = sqlite3.connect("my_mri.db")
                connection.execute("PRAGMA foreign_keys = ON")
                cursor = connection.cursor()
                cursor.execute("DELETE FROM doctors WHERE doctor_id = ?", (self.doctor_id,))
                connection.commit()
                connection.close()

                self.parent_window.load_doctor_info()

        except Exception as e:
            print(f"Error deleting doctor record: {e}")
            QMessageBox.critical(self, "Error", f"Error during deletion: {str(e)}")

    def set_cursor_styles(self):
        self.edit_button.setCursor(Qt.PointingHandCursor)
        self.delete_button.setCursor(Qt.PointingHandCursor)

    def apply_button_styles(self):
        self.edit_button.setStyleSheet("""
            QPushButton {
                background-color: blue;
                border: none;
                border-radius: 5px;
            }
            QPushButton:pressed {
                padding-left: 2px;
                padding-top: 2px;
            }
        """)

        self.delete_button.setStyleSheet("""
            QPushButton {
                background-color: red;
                border: none;
                border-radius: 5px;
            }
            QPushButton:pressed {
                padding-left: 2px;
                padding-top: 2px;
            }
        """)




class PredictPathologyDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("AI Pathology Prediction")
        self.setMinimumSize(1100, 600)
        self.setMaximumWidth(1100)  # Limite la largeur maximale
        
        # Style moderne
            
        self.setStyleSheet("""
            QDialog {
                background-color: #f5f7fa;
                font-family: 'Segoe UI', Arial, sans-serif;
            }
            QLabel {
                color: #333;
                font-size: 14px;
            }
            QPushButton {
                background-color: #006dd9;
                color: white;
                border: none;
                border-radius: 4px;
                padding: 8px 16px;
                font-size: 14px;
                min-width: 100px;
            }
            QPushButton:hover {
                background-color: #0053a7;
            }
            QPushButton:pressed {
                background-color: #0053a7;
            }
            QComboBox QAbstractItemView {
                selection-background-color: #0078d7;
                selection-color: white;
            }
            QComboBox, QLineEdit {
                border: 1px solid #ddd;
                border-radius: 4px;
                padding: 6px;
                background-color: white;
                min-width: 200px;
            }
            QTableWidget {
                background-color: white;
                border: 1px solid #ddd;
                border-radius: 4px;
                gridline-color: #eee;
                font-size: 13px;
            }
            QHeaderView::section {
                background-color: #006dd9;
                color: white;
                padding: 6px;
                border: none;
            }
            QTextEdit {
                border: 1px solid #ddd;
                border-radius: 4px;
                padding: 8px;
                background-color: white;
                font-size: 13px;
            }
            QGroupBox {
                border: 1px solid #ddd;
                border-radius: 4px;
                margin-top: 10px;
                padding-top: 15px;
                font-weight: bold;
                background-color: white;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 3px;
            }
        """)
        
        # Load the trained model
        self.model = None
        try:
            self.model = load_model('trained_model3000classes_adni_cnnoff098.keras')
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Could not load AI model: {str(e)}")

        self.parkinson_model = None
        try:
            self.parkinson_model = load_model('cnn3d_model.keras')
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Could not load Parkinson model: {str(e)}")    
        
        # Store selected patient and images
        self.selected_patient = None
        self.image_paths = []
        
        self.init_ui()
        
    def init_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(15, 15, 15, 15)
        main_layout.setSpacing(10)
        
        # Header
        header = QLabel("AI Pathology Prediction System")
        header.setStyleSheet("font-size: 20px; font-weight: bold; color: #2c3e50;")
        header.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(header)
        
        # Top section with patient and pathology selection
        top_section = QHBoxLayout()
        
        # Patient selection group
        patient_group = QGroupBox("Patient Information")
        patient_layout = QVBoxLayout()
        patient_layout.setContentsMargins(10, 15, 10, 10)
        
        # Patient selection combo
        patient_select_layout = QHBoxLayout()
        patient_select_layout.addWidget(QLabel("Select Patient:"))
        
        self.patient_combo = QComboBox()
        self.patient_combo = QComboBox()
        self.patient_combo.setStyleSheet("""
            QComboBox QAbstractItemView {
                selection-background-color: #0078d7;
                selection-color: black;
            }
""")

        self.load_patients()
        patient_select_layout.addWidget(self.patient_combo, 1)
        patient_layout.addLayout(patient_select_layout)
        
        # Patient info display
        self.patient_info_label = QLabel("No patient selected")
        self.patient_info_label.setWordWrap(True)
        self.patient_info_label.setStyleSheet("background-color: #f8f9fa; padding: 10px; border-radius: 4px;")
        patient_layout.addWidget(self.patient_info_label)
        
        patient_group.setLayout(patient_layout)
        top_section.addWidget(patient_group, 1)  # Stretch factor 1
        
        # Pathology selection group
        pathology_group = QGroupBox("Pathology Analysis")
        pathology_layout = QVBoxLayout()
        pathology_layout.setContentsMargins(10, 15, 10, 10)
        
        # Pathology type selection
        pathology_select_layout = QHBoxLayout()
        pathology_select_layout.addWidget(QLabel("Select Pathology:"))
        
        self.pathology_combo = QComboBox()
        self.pathology_combo.addItems(["Alzheimer"])
        self.pathology_combo.addItems(["Parkinson"])
        pathology_select_layout.addWidget(self.pathology_combo, 1)
        pathology_layout.addLayout(pathology_select_layout)
        self.pathology_combo.setStyleSheet("""
            QComboBox QAbstractItemView {
                selection-background-color: #0078d7;
                selection-color: black;
            }
""")
        
        # Image selection buttons
        image_btn_layout = QHBoxLayout()
        self.select_images_btn = QPushButton("Select medical Images")
        self.select_images_btn.setIcon(QIcon.fromTheme("document-open"))
        self.select_images_btn.clicked.connect(self.select_images)
        image_btn_layout.addWidget(self.select_images_btn)
        
        self.clear_images_btn = QPushButton("Clear Images")
        self.clear_images_btn.setIcon(QIcon.fromTheme("edit-clear"))
        self.clear_images_btn.clicked.connect(self.clear_images)
        image_btn_layout.addWidget(self.clear_images_btn)
        pathology_layout.addLayout(image_btn_layout)
        
        # --- NEW: Check images button ---------------------------------
        self.check_images_btn = QPushButton("Check images")
        self.check_images_btn.setEnabled(False)               # disabled by default
        self.check_images_btn.clicked.connect(self.open_image_viewer)
        image_btn_layout.addWidget(self.check_images_btn)
        # --------------------------------------------------------------

        self.image_label = QLabel("No images selected")
        self.image_label.setStyleSheet("font-style: italic; color: #666;")
        pathology_layout.addWidget(self.image_label)
        
        pathology_group.setLayout(pathology_layout)
        top_section.addWidget(pathology_group, 1)  # Stretch factor 1
        
        main_layout.addLayout(top_section)
        # image checker
        

        # Prediction button
        self.predict_btn = QPushButton("Run AI Analysis")
        self.predict_btn.setStyleSheet("background-color: #27ae60; font-weight: bold;")
        self.predict_btn.setIcon(QIcon.fromTheme("system-run"))
        self.predict_btn.clicked.connect(self.predict_pathology)
        main_layout.addWidget(self.predict_btn, 0, Qt.AlignCenter)
        
        # Results section - horizontal layout
        results_section = QHBoxLayout()
        
        # Left column - results table
        left_column = QVBoxLayout()
        
        results_group = QGroupBox("Analysis Results")
        results_layout = QVBoxLayout()
        results_layout.setContentsMargins(10, 15, 10, 10)
        
        self.results_table = QTableWidget()
        self.configure_results_table("Alzheimer")  # Valeur par défaut
        self.results_table.verticalHeader().setVisible(False)
        self.results_table.setEditTriggers(QTableWidget.NoEditTriggers)
        results_layout.addWidget(self.results_table)
        
        self.stage_label = QLabel()
        self.stage_label.setStyleSheet("font-size: 16px; font-weight: bold; color: #2c3e50;")
        self.stage_label.setAlignment(Qt.AlignCenter)
        results_layout.addWidget(self.stage_label)
        
        results_group.setLayout(results_layout)
        left_column.addWidget(results_group)
        
        results_section.addLayout(left_column, 1)  # Stretch factor 1
        
        # Right column - medical report
        right_column = QVBoxLayout()
        
        report_group = QGroupBox("Medical Report")
        report_layout = QVBoxLayout()
        report_layout.setContentsMargins(10, 15, 10, 10)
        
        self.report_text = QTextEdit()
        self.report_text.setReadOnly(True)
        report_layout.addWidget(self.report_text)
        
        self.save_report_btn = QPushButton("Save Medical Report")
        self.save_report_btn.setStyleSheet("background-color: #006dd9;")
        self.save_report_btn.setIcon(QIcon.fromTheme("document-save"))
        self.save_report_btn.clicked.connect(self.save_medical_report)
        self.save_report_btn.setEnabled(False)
        report_layout.addWidget(self.save_report_btn, 0, Qt.AlignRight)
        
        report_group.setLayout(report_layout)
        right_column.addWidget(report_group)
        
        results_section.addLayout(right_column, 2)  # More space for report (stretch factor 2)
        
        main_layout.addLayout(results_section, 1)  # Main stretch for results section
        
        self.setLayout(main_layout)
        
        # Connect patient selection change
        self.patient_combo.currentIndexChanged.connect(self.update_patient_info)
        # le pathology_combo:
        self.pathology_combo.currentIndexChanged.connect(self.on_pathology_changed)
    
    def on_pathology_changed(self, index):
        """Méthode appelée lorsque la pathologie sélectionnée change"""
        selected_pathology = self.pathology_combo.currentText()
        self.configure_results_table(selected_pathology)
        self.clear_results()  # Efface les résultats précédents
    def load_patients(self):
        try:
            connection = sqlite3.connect("my_mri.db")
            cursor = connection.cursor()
            
            cursor.execute("SELECT patient_id, name FROM patient_ad")
            patients = cursor.fetchall()
            
            self.patient_combo.clear()
            for patient_id, name in patients:
                self.patient_combo.addItem(f"{name} ", patient_id)
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Could not load patients: {str(e)}")
        finally:
            connection.close()
            
    def update_patient_info(self, index):
        if index < 0:
            return
            
        patient_id = self.patient_combo.itemData(index)
        
        try:
            connection = sqlite3.connect("my_mri.db")
            cursor = connection.cursor()
            
            cursor.execute("""
                SELECT name, email, gender, dateofbirth, phone, age, pathology, imagery
                FROM patient_ad
                WHERE patient_id = ?
            """, (patient_id,))

            patient_data = cursor.fetchone()
            
            if patient_data:
                name, email, gender, dob, phone, age, pathology, imagery = patient_data
                info_text = (
                    f"<b>Name:</b> {name}<br>"
                    f"<b>Gender:</b> {gender}<br>"
                    f"<b>Date of Birth:</b> {dob}<br>"
                    f"<b>Age:</b> {age}<br>"
                    f"<b>Current Pathology:</b> {pathology if pathology else 'Not specified'}<br>"
                    f"<b>Contact:</b> {phone} | {email}"
                )
                self.patient_info_label.setText(info_text)
                self.selected_patient = patient_id
                self.selected_imageryDir = imagery
                self.clear_results()  # Clear previous results when patient changes
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Could not load patient info: {str(e)}")
        finally:
            connection.close()
            
    def clear_results(self):
        """Efface les résultats précédents et configure le tableau selon la pathologie sélectionnée"""
        selected_pathology = self.pathology_combo.currentText()
        self.configure_results_table(selected_pathology)
        self.results_table.setRowCount(0)
        self.stage_label.clear()
        self.report_text.clear()
        self.save_report_btn.setEnabled(False)
            
    # NEW content – paste exactly this
    def select_images(self):
        if not getattr(self, "selected_imageryDir", None):
            QMessageBox.warning(self, "Warning",
                                "No imagery folder recorded for this patient.")
            return

        root_dir = Path(self.selected_imageryDir).resolve()

        dlg = QFileDialog(self, "Select medical images", str(root_dir))
        dlg.setFileMode(QFileDialog.ExistingFiles)
        dlg.setNameFilter("Images (*.png *.jpg *.jpeg *.dcm *.npz)")
        dlg.setOption(QFileDialog.DontUseNativeDialog, True)  # force Qt dialog

        # lock user inside the imagery folder
        def keep_inside(folder):
            try:
                if not Path(folder).resolve().is_relative_to(root_dir):
                    dlg.setDirectory(str(root_dir))
            except AttributeError:        # Qt ≤ 6.1 fallback
                if str(root_dir) not in Path(folder).resolve().parents:
                    dlg.setDirectory(str(root_dir))

        dlg.directoryEntered.connect(keep_inside)

        if dlg.exec():
            self.image_paths = [str(p) for p in dlg.selectedFiles()]
            self.image_label.setText(f"Selected {len(self.image_paths)} medical image(s)")
            self.check_images_btn.setEnabled(bool(self.image_paths))
            self.clear_results()

                
    def clear_images(self):
        self.image_paths = []
        self.image_label.setText("No images selected")
        self.clear_results()
        self.check_images_btn.setEnabled(False)
    # ───────── NEW METHOD ─────────
    def open_image_viewer(self):
        if not self.image_paths:
            return
        if self.pathology_combo.currentText() == "Alzheimer":
            PNGViewerDialog(self.image_paths, self).exec()
        else:  # Parkinson
            VolumeViewerDialog(self.image_paths[0], self).exec()
    # ──────────────────────────────
 
    def preprocess_image(self, image_path):
        try:
            # Load image in grayscale
            img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
            if img is None:
                raise ValueError(f"Unable to load image: {image_path}")

            # Background removal
            blurred = cv2.GaussianBlur(img, (5, 5), 0)
            mask = cv2.adaptiveThreshold(
                blurred, 255,
                cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                cv2.THRESH_BINARY_INV, 11, 2
            )
            contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

            if contours:
                largest_contour = max(contours, key=cv2.contourArea)
                contour_mask = np.zeros_like(img)
                cv2.drawContours(contour_mask, [largest_contour], -1, 255, cv2.FILLED)
                img = cv2.bitwise_and(img, img, mask=contour_mask)

            # Histogram equalization
            img = cv2.equalizeHist(img)

            # CLAHE
            clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
            img = clahe.apply(img)

            # Gaussian blur
            img = cv2.GaussianBlur(img, (5, 5), sigmaX=1)

            # Resize with padding (224x224)
            h, w = img.shape
            target_size = (224, 224)
            scale = min(target_size[1] / w, target_size[0] / h)
            new_w, new_h = int(w * scale), int(h * scale)
            resized_img = cv2.resize(img, (new_w, new_h))

            # Create black image and center the resized image
            new_img = np.zeros(target_size, dtype=img.dtype)
            x_offset = (target_size[1] - new_w) // 2
            y_offset = (target_size[0] - new_h) // 2
            new_img[y_offset:y_offset+new_h, x_offset:x_offset+new_w] = resized_img

            # Normalization and add channel dimension
            new_img = new_img.astype('float32') / 255.0
            new_img = np.expand_dims(new_img, axis=-1)  # Shape: (224, 224, 1)

            return new_img

        except Exception as e:
            print(f"Error preprocessing image {image_path}: {str(e)}")
            return None
        


    def preprocess_parkinson_image(self, npz_path):
        """Load and preprocess a 3D volume from .npz"""
        try:
            volume = np.load(npz_path)["arr_0"]

            if volume.ndim != 3:
                raise ValueError("Not a 3D volume")

            # Crop to striatum
            x0, x1 = int(volume.shape[0]*0.25), int(volume.shape[0]*0.75)
            y0, y1 = int(volume.shape[1]*0.25), int(volume.shape[1]*0.75)
            z0, z1 = 35, 49
            if volume.shape[2] < z1:
                raise ValueError(f"Volume has only {volume.shape[2]} slices in Z. Need at least 49.")
            cropped = volume[x0:x1, y0:y1, z0:z1]

            # Background clip
            low_clip = np.percentile(cropped, 30)
            cropped = np.where(cropped < low_clip, 0, cropped)

            # Check skimage version
            new_skimage = version.parse(skimage_version) >= version.parse("0.19")

            # Denoise
            sigma = estimate_sigma(cropped, channel_axis=None if new_skimage else -1, average_sigmas=True)
            cropped = denoise_nl_means(cropped, h=0.8*sigma, fast_mode=True,
                                    patch_size=3, patch_distance=5,
                                    channel_axis=None if new_skimage else -1)

            # Z-score normalization
            normalized = (cropped - cropped.mean()) / (cropped.std() + 1e-8)

            return normalized.astype(np.float32)

        except Exception as e:
            print(f"Erreur de prétraitement du volume {npz_path}: {e}")
            return None  
            
    def predict_pathology(self):
        if not self.selected_patient:
            QMessageBox.warning(self, "Warning", "Please select a patient first")
            return
            
        if not self.image_paths:
            QMessageBox.warning(self, "Warning", "Please select at least one medical image")
            return
            
        if not self.model:
            QMessageBox.critical(self, "Error", "AI model not loaded")
            return
            
        selected_pathology = self.pathology_combo.currentText()
        
        if selected_pathology == "Alzheimer":
            print("jkskkkkkkkkkkkkkkkkkkk")
            try:
                # Process all selected images
                processed_images = []
                for img_path in self.image_paths:
                    processed_img = self.preprocess_image(img_path)
                    if processed_img is not None:
                        processed_images.append(processed_img)
                        
                if not processed_images:
                    QMessageBox.warning(self, "Warning", "No valid images to process")
                    return
                    
                # Convert to numpy array
                images_array = np.array(processed_images)
                
                # Make predictions
                predictions = self.model.predict(images_array)
                
                # Calculate average probabilities across all images
                avg_probabilities = np.mean(predictions, axis=0) * 100
                
                # Display results in table
                self.display_results(avg_probabilities)
                
                # Determine stage and generate report
                self.generate_medical_report(avg_probabilities)
                
                # Enable save button
                self.save_report_btn.setEnabled(True)
                
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Prediction failed: {str(e)}")

        elif selected_pathology == "Parkinson":
            if not self.parkinson_model:
                QMessageBox.critical(self, "Error", "Parkinson model not loaded")
                return
                
            try:
                # Vérifier que nous avons bien un fichier .npz
                npz_paths = [p for p in self.image_paths if p.lower().endswith('.npz')]
                if not npz_paths:
                    QMessageBox.warning(self, "Warning", 
                                      "Please select at least one .npz file for Parkinson analysis")
                    return
                    
                # Prétraiter le volume 3D
                processed_volume = self.preprocess_parkinson_image(npz_paths[0])
                if processed_volume is None:
                    QMessageBox.warning(self, "Warning", "Failed to process the 3D volume")
                    return
                
                # Préparer l'input pour le modèle (ajouter dimension batch et channel)
                input_data = np.expand_dims(processed_volume[..., np.newaxis], axis=0)
                
                # Faire la prédiction
                prediction = self.parkinson_model.predict(input_data)
                pd_probability = float(prediction[0][0]) * 100  # Convertir en pourcentage
                hc_probability = 100 - pd_probability
                
                # Afficher les résultats
                self.results_table.setRowCount(1)
                self.results_table.setItem(0, 0, QTableWidgetItem(f"{hc_probability:.2f}"))
                self.results_table.setItem(0, 1, QTableWidgetItem(f"{pd_probability:.2f}"))
                
                # Centrer les valeurs dans le tableau
                for col in range(2):
                    item = self.results_table.item(0, col)
                    item.setTextAlignment(Qt.AlignCenter)
                    if (col == 1 and pd_probability > 50) or (col == 0 and pd_probability <= 50):
                        item.setBackground(QColor(76, 175, 80, 150))
                
                # Générer le rapport médical
                self.generate_parkinson_report(np.array([pd_probability]))
                
                # Activer le bouton de sauvegarde
                self.save_report_btn.setEnabled(True)
                
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Parkinson prediction failed: {str(e)}")
    

    def display_parkinson_results(self, probabilities):
        """Afficher les résultats pour Parkinson"""
        self.results_table.setRowCount(1)
        
        # Format des probabilités avec 2 décimales
        hc_prob = f"{100 - probabilities[0]:.2f}"  # Probabilité HC = 100 - PD
        pd_prob = f"{probabilities[0]:.2f}"
        
        # Créer et ajouter les items
        self.results_table.setItem(0, 0, QTableWidgetItem(hc_prob))
        self.results_table.setItem(0, 1, QTableWidgetItem(pd_prob))
        
        # Centrer le texte et mettre en évidence
        for col in range(2):
            item = self.results_table.item(0, col)
            item.setTextAlignment(Qt.AlignCenter)
            if (col == 1 and probabilities[0] > 50) or (col == 0 and probabilities[0] <= 50):
                item.setBackground(QColor(76, 175, 80, 150))

    def configure_results_table(self, pathology):
        """Configure le tableau de résultats selon la pathologie sélectionnée"""
        if pathology == "Parkinson":
            print("\n\n hekkkkkkkkkkkk")
            self.results_table.setColumnCount(2)
            self.results_table.setHorizontalHeaderLabels(["HC (%)", "PD (%)"])
        else:  # Alzheimer
            self.results_table.setColumnCount(3)
            self.results_table.setHorizontalHeaderLabels(["AD (%)", "CN (%)", "MCI (%)"])
        
        # Ajuster la largeur des colonnes
        header = self.results_table.horizontalHeader()
        for i in range(self.results_table.columnCount()):
            header.setSectionResizeMode(i, QHeaderView.Stretch)

    def generate_parkinson_report(self, probabilities):
        """Générer un rapport médical détaillé pour Parkinson"""
        current_date = QDateTime.currentDateTime().toString("d MMMM yyyy")
        patient_name = self.patient_combo.currentText().split(" (ID:")[0]
        
        # Déterminer le diagnostic
        diagnosis = "PD (Parkinson's Disease)" if probabilities[0] > 50 else "HC (Healthy Control)"
        
        report_header = f"""
        <h3 style='color: #2c3e50;'>RAPPORT D'IMAGERIE MÉDICALE - DaTSCAN</h3>
        <p><b>Patient :</b> {patient_name}<br>
        <b>Date :</b> {current_date}<br>
        <b>Examen :</b> DaTSCAN cérébral - Évaluation de la fonction dopaminergique</p>
        <hr>
        """
        
        findings_header = "<h4 style='color: #2c3e50;'>OBSERVATIONS :</h4>"
        impression_header = "<h4 style='color: #2c3e50;'>CONCLUSION :</h4>"
        
        if diagnosis == "PD (Parkinson's Disease)":
            findings = """
            <p>L'examen DaTSCAN montre une asymétrie marquée de la fixation du traceur au niveau des noyaux gris centraux, 
            avec une réduction significative de la fixation du ligand dans le striatum postérieur, plus prononcée du côté controlatéral 
            aux symptômes cliniques. Cette diminution de la densité des transporteurs de la dopamine (DAT) est caractéristique 
            d'une dénervation dopaminergique nigrostriée.</p>
            """
            
            impression = f"""
            <p>1. Les résultats sont <b>compatibles avec une maladie de Parkinson idiopathique</b> (Probabilité PD: {probabilities[0]:.1f}%).</p>
            <p>2. Le patron de déplétion striatale est typique d'une atteinte neurodégénérative de type synucléinopathie.</p>
            <p>3. Recommandations :
                <ul>
                    <li>Consultation neurologique spécialisée</li>
                    <li>Évaluation motrice et cognitive complète</li>
                    <li>Début d'un traitement dopaminergique si indication clinique</li>
                    <li>Suivi régulier de l'évolution</li>
                </ul>
            </p>
            """
        else:  # HC (Healthy Control)
            findings = """
            <p>La fixation du traceur est symétrique et homogène dans les régions striatales, avec un rapport striatum/non-spécifique 
            dans les limites de la normale. Aucune asymétrie significative ni réduction focale de la fixation n'est observée.</p>
            """
            
            impression = f"""
            <p>1. Le DaTSCAN est <b>normal</b>, sans signe de dénervation dopaminergique (Probabilité PD: {probabilities[0]:.1f}%).</p>
            <p>2. Les résultats n'évoquent pas de maladie de Parkinson ou autre syndrome parkinsonien dégénératif.</p>
            <p>3. Recommandations :
                <ul>
                    <li>Poursuite des investigations si la symptomatologie clinique persiste</li>
                    <li>Éliminer d'autres causes de tremblement ou de rigidité si nécessaire</li>
                </ul>
            </p>
            """
        
        full_report = report_header + findings_header + findings + impression_header + impression
        self.report_text.setHtml(full_report)
        
        # Mettre à jour le diagnostic dans le label
        self.stage_label.setText(f"Diagnosis: <span style='color: #e74c3c;'>{diagnosis}</span>")
        
        # Mettre à jour le dossier du patient
        self.update_patient_pathology(diagnosis.split(" ")[0])

    def display_results(self, probabilities):
        """Display the prediction probabilities in the table"""
        self.results_table.setRowCount(1)
        
        # Format probabilities with 2 decimal places
        ad_prob = f"{probabilities[0]:.2f}"
        cn_prob = f"{probabilities[1]:.2f}"
        mci_prob = f"{probabilities[2]:.2f}"
        
        # Create and add items
        self.results_table.setItem(0, 0, QTableWidgetItem(ad_prob))
        self.results_table.setItem(0, 1, QTableWidgetItem(cn_prob))
        self.results_table.setItem(0, 2, QTableWidgetItem(mci_prob))
        
        # Center align and highlight
        for col in range(3):
            item = self.results_table.item(0, col)
            item.setTextAlignment(Qt.AlignCenter)
        
        max_index = np.argmax(probabilities)
        if probabilities[max_index] > 50:
            self.results_table.item(0, max_index).setBackground(QColor(76, 175, 80, 150))
    
    def generate_medical_report(self, probabilities):
        """Generate a detailed medical report based on the predictions"""
        pathologies = ["AD (Alzheimer's Disease)", "CN (Cognitively Normal)", "MCI (Mild Cognitive Impairment)"]
        dominant_idx = np.argmax(probabilities)
        dominant_pathology = pathologies[dominant_idx]

        # Update label with diagnosis only
        self.stage_label.setText(f"Diagnosis: <span style='color: #e74c3c;'>{dominant_pathology}</span>")

        # Generate detailed report based only on pathology
        report = self.generate_detailed_report(dominant_pathology, probabilities)
        self.report_text.setHtml(report)

        # Update patient record in database
        self.update_patient_pathology(dominant_pathology.split(" ")[0])

    
    def generate_detailed_report(self, pathology, probabilities):
        """Generate a professional and realistic medical report based on axial MRI image analysis only"""
        current_date = QDateTime.currentDateTime().toString("d MMMM yyyy")
        patient_name = self.patient_combo.currentText().split(" (ID:")[0]

        report_header = f"""
        <h3 style='color: #2c3e50;'>RAPPORT D'IMAGERIE MÉDICALE</h3>
        <p><b>Patient :</b> {patient_name}<br>
        <b>Date :</b> {current_date}<br>
        <b>Examen :</b> IRM cérébrale (coupes axiales uniquement) - Dépistage de la maladie d'Alzheimer</p>
        <hr>
        """

        findings_header = "<h4 style='color: #2c3e50;'>OBSERVATIONS :</h4>"
        impression_header = "<h4 style='color: #2c3e50;'>CONCLUSION :</h4>"

        if pathology == "AD (Alzheimer's Disease)":
            findings = """
            <p>Sur les coupes axiales disponibles, on observe un élargissement des cornes temporales des ventricules latéraux, 
            avec une réduction du volume hippocampique bilatéral, particulièrement dans la région mesiale du lobe temporal. 
            Cette réduction de volume peut être suggestive d'une atrophie hippocampique caractéristique de la maladie d'Alzheimer.</p>

            <p>Les sillons corticaux sont également proéminents, ce qui suggère une perte de volume généralisée. 
            L'atrophie observée semble plus marquée que ce qui serait attendu pour l’âge du patient.</p>
            """

            impression = f"""
            <p>1. Les signes visibles sur les images axiales sont <b>compatibles avec une pathologie de type {pathology}</b> (Probabilité : {probabilities[0]:.1f}%).</p>
            <p>2. La réduction de volume hippocampique est significative et compatible avec une atrophie cérébrale neurodégénérative.</p>
            <p>3. Recommandations :
                <ul>
                    <li>Évaluation neuropsychologique approfondie</li>
                    <li>Dosage des biomarqueurs dans le LCR (tau, β-amyloïde) si possible</li>
                    <li>Consultation mémoire ou neurologique spécialisée</li>
                    <li>Accompagnement médico-social précoce si besoin</li>
                </ul>
            </p>
            """

        elif pathology == "MCI (Mild Cognitive Impairment)":
            findings = """
            <p>Les images axiales montrent une légère réduction du volume hippocampique, principalement dans la région antérieure, avec une dilatation modérée des cornes temporales. 
            Bien que ces signes soient compatibles avec une atrophie précoce, leur intensité reste modérée.</p>
            <p>Les sillons corticaux sont également légèrement proéminents, indiquant une perte de volume cérébrale légère, mais le modèle reste difficile à interpréter sans davantage de coupes.</p>
            """

            impression = f"""
            <p>1. Les éléments visibles sont <b>compatibles avec un trouble cognitif léger (MCI)</b> (Probabilité : {probabilities[2]:.1f}%).</p>
            <p>2. La réduction du volume hippocampique pourrait être un indicateur précoce d’un début de neurodégénérescence.</p>
            <p>3. Recommandations :
                <ul>
                    <li>Suivi clinique régulier de la mémoire et des fonctions cognitives</li>
                    <li>Tests neuropsychologiques standardisés</li>
                    <li>Mode de vie actif : stimulation cognitive et activité physique régulière</li>
                    <li>Éventuelle orientation vers un centre mémoire</li>
                </ul>
            </p>
            """

        else:  # CN (Cognitively Normal)
            findings = """
            <p>Les images axiales montrent des structures cérébrales globalement préservées. 
            Aucun signe d'atrophie hippocampique n'est visible, et les ventricules ainsi que les sillons corticaux sont dans les limites normales pour l’âge.</p>
            <p>Le volume cérébral est préservé et aucune perte de volume significative n’est identifiée sur les coupes axiales disponibles.</p>
            """

            impression = f"""
            <p>1. L’imagerie est <b>compatible avec un fonctionnement cérébral normal</b> pour l’âge (Probabilité : {probabilities[1]:.1f}%).</p>
            <p>2. Aucun signe visible d’atrophie hippocampique ni de processus neurodégénératif sur les coupes axiales.</p>
            <p>3. Recommandations :
                <ul>
                    <li>Surveillance clinique selon les plaintes du patient</li>
                    <li>Hygiène de vie cérébrale : sommeil, activité mentale, alimentation équilibrée</li>
                    <li>Pas d'indication d'exploration complémentaire à ce stade</li>
                </ul>
            </p>
            """

        full_report = report_header + findings_header + findings + impression_header + impression
        return full_report


    
    def update_patient_pathology(self, pathology):
        try:
            connection = sqlite3.connect("my_mri.db")
            cursor = connection.cursor()
            
            # Map prediction to full pathology name
            pathology_map = {
                "AD": "Alzheimer's Disease",
                "CN": "Cognitively Normal",
                "MCI": "Mild Cognitive Impairment"
            }
            
            full_pathology = pathology_map.get(pathology, pathology)
            
            cursor.execute("""
                UPDATE patient_ad 
                SET pathology = ?
                WHERE patient_id = ?
            """, (full_pathology, self.selected_patient))
            
            connection.commit()
            
        except Exception as e:
            print(f"Error updating patient pathology: {e}")
        finally:
            connection.close()
    
    def save_medical_report(self):
        """Save the medical report to the database with timestamp"""
        if not self.selected_patient or not self.report_text.toPlainText():
            QMessageBox.warning(self, "Warning", "No report to save")
            return
            
        try:
            connection = sqlite3.connect("my_mri.db")
            cursor = connection.cursor()
            
            # Create reports table if it doesn't exist
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS medical_reports (
                    report_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    patient_id INTEGER,
                    report_date TEXT,
                    pathology TEXT,
                    probabilities TEXT,
                    report_content TEXT,
                    FOREIGN KEY (patient_id) REFERENCES patient_ad (patient_id)
                )
            """)
            
            # Get current date/time
            report_date = QDateTime.currentDateTime().toString("yyyy-MM-dd HH:mm:ss")
            
            # Get pathology and probabilities
            pathology = self.stage_label.text().split("Diagnosis: ")[1].split(" | ")[0].replace("<span style='color: #e74c3c;'>", "").replace("</span>", "")
            probabilities = []
            for col in range(3):
                item = self.results_table.item(0, col)
                if item:
                    probabilities.append(item.text())
            
            # Insert report
            cursor.execute("""
                INSERT INTO medical_reports 
                (patient_id, report_date, pathology, probabilities, report_content)
                VALUES (?, ?, ?, ?, ?)
            """, (
                self.selected_patient,
                report_date,
                pathology,
                ",".join(probabilities),
                self.report_text.toHtml()
            ))
            
            connection.commit()
            QMessageBox.information(self, "Success", "Medical report saved successfully")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Could not save report: {str(e)}")
        finally:
            connection.close()




# ╔════════════════════════════════════════════════════════════╗
# ║                 IMAGE-VIEWER HELPER CLASSES               ║
# ╚════════════════════════════════════════════════════════════╝
def _slice_to_qpix(arr2d, cmap=cm.jet) -> QPixmap:
    """
    2-D numpy → colour QPixmap.
    • makes data contiguous
    • min-max window (1–99 %ile) → uint8
    • applies matplotlib colormap
    """
    if arr2d.ndim != 2:
        raise ValueError("Need 2-D array")

    slice_ = np.ascontiguousarray(arr2d.astype(np.float32))

    # window/level – ignore outliers
    lo, hi = np.percentile(slice_, (1, 99))
    if hi <= lo:
        hi = lo + 1
    slice_ = np.clip((slice_ - lo) / (hi - lo), 0, 1)

    # apply colormap → RGBA float in 0-1
    rgba = cmap(slice_)           # (H,W,4)
    rgb  = (rgba[..., :3] * 255).astype(np.uint8)   # drop alpha

    h, w = slice_.shape
    qimg = QImage(rgb.data, w, h, 3*w, QImage.Format_RGB888)
    return QPixmap.fromImage(qimg).scaled(
        320, 320, Qt.KeepAspectRatio, Qt.SmoothTransformation)


class PNGViewerDialog(QDialog):
    """Flip through PNG/JPG slices with arrows + slider."""
    def __init__(self, paths, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Image viewer")
        self.paths = paths
        self.idx   = 0

        self.label  = QLabel(alignment=Qt.AlignCenter)
        self.label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        self.slider = QSlider(Qt.Horizontal, minimum=0, maximum=len(paths)-1)
        self.slider.valueChanged.connect(self.goto)

        prev_btn = QPushButton("←")
        next_btn = QPushButton("→")
        prev_btn.clicked.connect(lambda: self.move(-1))
        next_btn.clicked.connect(lambda: self.move(+1))

        h = QHBoxLayout(); h.addWidget(prev_btn); h.addWidget(self.slider); h.addWidget(next_btn)
        v = QVBoxLayout(self); v.addWidget(self.label, 1); v.addLayout(h)

        self.load_current()

    # helpers
    def move(self, step):
        self.idx = (self.idx + step) % len(self.paths)
        self.slider.setValue(self.idx)

    def goto(self, i):
        self.idx = i
        self.load_current()

    def load_current(self):
        img = cv2.imread(self.paths[self.idx], cv2.IMREAD_GRAYSCALE)
        if img is not None:
            self.label.setPixmap(_slice_to_qpix(img))

class VolumeViewerDialog(QDialog):
    """Colour DaT-SPECT viewer with orientation labels."""
    def __init__(self, npz_path, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Volume viewer")

        vol = np.load(npz_path)["arr_0"]          # (X,Y,Z)
        self.ax, self.co, self.sa = vol.shape
        self.vol = vol

        # widgets -------------------------------------
        self.lbl_ax = QLabel(alignment=Qt.AlignCenter)
        self.lbl_co = QLabel(alignment=Qt.AlignCenter)
        self.lbl_sa = QLabel(alignment=Qt.AlignCenter)

        # three sliders  (FIXED)
        s_ax = QSlider(Qt.Horizontal);  s_ax.setRange(0, self.ax-1);  s_ax.setValue(self.ax//2)
        s_co = QSlider(Qt.Horizontal);  s_co.setRange(0, self.co-1);  s_co.setValue(self.co//2)
        s_sa = QSlider(Qt.Horizontal);  s_sa.setRange(0, self.sa-1);  s_sa.setValue(self.sa//2)

        s_ax.valueChanged.connect(lambda i: self.show('ax', i))
        s_co.valueChanged.connect(lambda i: self.show('co', i))
        s_sa.valueChanged.connect(lambda i: self.show('sa', i))


        def block(title, label, slider):
            title_lbl = QLabel(f"<b>{title}</b>", alignment=Qt.AlignCenter)
            v = QVBoxLayout(); v.addWidget(title_lbl); v.addWidget(label, 1); v.addWidget(slider)
            w = QWidget(); w.setLayout(v); return w

        lay = QHBoxLayout(self)
        lay.addWidget(block("Axial",    self.lbl_ax, s_ax))
        lay.addWidget(block("Coronal",  self.lbl_co, s_co))
        lay.addWidget(block("Sagittal", self.lbl_sa, s_sa))

        # first draw
        self.show('ax', self.ax//2)
        self.show('co', self.co//2)
        self.show('sa', self.sa//2)

    def show(self, plane, idx):
        # 1 — grab correct slice
        if plane == 'ax':            # Z axis  (axial)
            img = self.vol[:, :, idx]
        elif plane == 'co':          # X axis  (coronal)
            img = self.vol[idx, :, :]
        else:                        # Y axis  (sagittal)
            img = self.vol[:, idx, :]

        # 2 — rotate 90° clockwise, then flip vertically → head-up, left-right correct
        img = np.rot90(img, k=-1)
        img = np.flipud(img)         # <- NEW line

        # 3 — display
        pix = _slice_to_qpix(img)
        {'ax': self.lbl_ax, 'co': self.lbl_co, 'sa': self.lbl_sa}[plane].setPixmap(pix)





from PySide6.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QLabel, QTableWidget, QTableWidgetItem, QTextEdit, QPushButton, QHeaderView, QFrame
from PySide6.QtCore import Qt, QDateTime
from PySide6.QtGui import QColor, QIcon, QFont
import sqlite3

class PatientHistoryDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Patient Prediction History")
        self.setMinimumSize(1200, 750)
        
        # Modern styling
        self.setStyleSheet("""
            QDialog {
                background-color: #f8f9fa;
                font-family: 'Segoe UI', Arial, sans-serif;
            }
            QLabel {
                color: #343a40;
                font-size: 14px;
            }
            QPushButton {
                background-color: #4e73df;
                color: white;
                border: none;
                border-radius: 4px;
                padding: 8px 16px;
                font-size: 14px;
                min-width: 100px;
            }
            QPushButton:hover {
                background-color: #3a5cb2;
            }
            QPushButton:pressed {
                background-color: #2c4a9e;
            }
            QPushButton:disabled {
                background-color: #d1d3e2;
            }
            QTableWidget {
                background-color: white;
                border: 1px solid #dddfeb;
                border-radius: 4px;
                gridline-color: #e3e6f0;
                font-size: 13px;
                selection-background-color: #e6f2ff;
            }
            QHeaderView::section {
                background-color: #4e73df;
                color: white;
                padding: 8px;
                border: none;
                font-weight: bold;
            }
            QTextEdit {
                border: 1px solid #dddfeb;
                border-radius: 4px;
                padding: 12px;
                background-color: white;
                font-size: 13px;
            }
            QFrame#separator {
                background-color: #e3e6f0;
                max-height: 1px;
                min-height: 1px;
            }
        """)
        
        self.init_ui()
        self.load_patients()
        
    def init_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)
        
        # Header
        header = QLabel("Patient Prediction History")
        header.setStyleSheet("font-size: 24px; font-weight: bold; color: #2e59a5;")
        header.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(header)
        
        # Patient selection
        patient_layout = QHBoxLayout()
        patient_layout.addWidget(QLabel("Select Patient:"))
        
        self.patient_combo = QComboBox()
        self.patient_combo.setMinimumWidth(300)
        self.patient_combo.setMinimumHeight(30)
        self.patient_combo.currentIndexChanged.connect(self.load_patient_history)
        patient_layout.addWidget(self.patient_combo)
        
        self.refresh_btn = QPushButton("Refresh")
        self.refresh_btn.setIcon(QIcon.fromTheme("view-refresh"))
        self.refresh_btn.clicked.connect(self.load_patient_history)
        patient_layout.addWidget(self.refresh_btn)
        
        main_layout.addLayout(patient_layout)
        
        # Separator
        separator = QFrame()
        separator.setFrameShape(QFrame.HLine)
        separator.setObjectName("separator")
        main_layout.addWidget(separator)
        
        # Main content area
        content_layout = QHBoxLayout()
        content_layout.setSpacing(20)
        
        # Left side - History table
        left_panel = QVBoxLayout()
        left_panel.setSpacing(10)
        
        table_header = QLabel("Prediction History")
        table_header.setStyleSheet("font-size: 16px; font-weight: bold; color: #2e59a5;")
        left_panel.addWidget(table_header)
        
        self.history_table = QTableWidget()
        self.history_table.setColumnCount(4)
        self.history_table.setHorizontalHeaderLabels(["Date", "Pathology", "Probabilities", "Actions"])
        self.history_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.history_table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self.history_table.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeToContents)
        self.history_table.horizontalHeader().setSectionResizeMode(3, QHeaderView.ResizeToContents)
        self.history_table.verticalHeader().setVisible(False)
        self.history_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.history_table.setSelectionMode(QTableWidget.SingleSelection)
        self.history_table.setEditTriggers(QTableWidget.NoEditTriggers)
        left_panel.addWidget(self.history_table)
        
        content_layout.addLayout(left_panel, 2)  # Stretch factor 1
        
        # Right side - Report viewer
        right_panel = QVBoxLayout()
        right_panel.setSpacing(10)
        
        report_header = QLabel("Medical Report")
        report_header.setStyleSheet("font-size: 16px; font-weight: bold; color: #2e59a5;")
        right_panel.addWidget(report_header)
        
        self.report_viewer = QTextEdit()
        self.report_viewer.setReadOnly(True)
        right_panel.addWidget(self.report_viewer)
        
        # Report actions
        report_actions = QHBoxLayout()
        
        
        right_panel.addLayout(report_actions)
        
        content_layout.addLayout(right_panel, 2)  # More space for report (stretch factor 2)
        
        main_layout.addLayout(content_layout, 1)  # Main stretch for content
        
        self.setLayout(main_layout)
        
    def load_patients(self):
        try:
            connection = sqlite3.connect("my_mri.db")
            cursor = connection.cursor()
            
            cursor.execute("SELECT patient_id, name FROM patient_ad ORDER BY name")
            patients = cursor.fetchall()
            
            self.patient_combo.clear()
            for patient_id, name in patients:
                self.patient_combo.addItem(f"{name} ", patient_id)
                
        except Exception as e:
            print(f"Error loading patients: {e}")
        finally:
            connection.close()
            
    def load_patient_history(self):
        if self.patient_combo.currentIndex() < 0:
            return
            
        patient_id = self.patient_combo.currentData()
        
        try:
            connection = sqlite3.connect("my_mri.db")
            cursor = connection.cursor()
            
            cursor.execute("""
                SELECT report_id, report_date, pathology, probabilities, report_content 
                FROM medical_reports 
                WHERE patient_id = ? 
                ORDER BY report_date DESC
            """, (patient_id,))
            
            reports = cursor.fetchall()
            
            self.history_table.setRowCount(len(reports))
            
            for row_idx, (report_id, report_date, pathology, probabilities, report_content) in enumerate(reports):
                # Date column
                date_item = QTableWidgetItem(report_date)
                date_item.setTextAlignment(Qt.AlignCenter)
                date_item.setData(Qt.UserRole + 1, report_id)  # Store report_id in the item
                self.history_table.setItem(row_idx, 0, date_item)
                
                # Pathology column
                pathology_item = QTableWidgetItem(pathology)
                pathology_item.setData(Qt.UserRole, report_content)  # Store report_content in the item
                self.history_table.setItem(row_idx, 1, pathology_item)
                
                # Probabilities column
                probs = probabilities.split(",")
                prob_text = f"AD: {probs[0]}% | CN: {probs[1]}% | MCI: {probs[2]}%" if len(probs) == 3 else probabilities
                prob_item = QTableWidgetItem(prob_text)
                prob_item.setTextAlignment(Qt.AlignCenter)
                self.history_table.setItem(row_idx, 2, prob_item)
                
                # Action column
                view_btn = QPushButton("View Report")
                view_btn.setStyleSheet("""
                    QPushButton {
                        background-color: #4e73df;
                        color: white;
                        border: none;
                        border-radius: 4px;
                        padding: 5px 10px;
                        font-size: 12px;
                    }
                    QPushButton:hover {
                        background-color: #3a5cb2;
                    }
                """)
                view_btn.setCursor(Qt.PointingHandCursor)
                view_btn.clicked.connect(lambda _, r=row_idx: self.show_report(r))
                
                # Set the button in the cell
                btn_widget = QWidget()
                btn_layout = QHBoxLayout(btn_widget)
                btn_layout.addWidget(view_btn)
                btn_layout.setAlignment(Qt.AlignCenter)
                btn_layout.setContentsMargins(0, 0, 0, 0)
                self.history_table.setCellWidget(row_idx, 3, btn_widget)
                
                # Set row height
                self.history_table.setRowHeight(row_idx, 40)
                
        except Exception as e:
            print(f"Error loading patient history: {e}")
        finally:
            connection.close()


            
    def show_report(self, row):
        # Get the report content from the pathology column (column 1)
        pathology_item = self.history_table.item(row, 1)
        if pathology_item:
            report_content = pathology_item.data(Qt.UserRole)
            if report_content:
                self.report_viewer.setHtml(report_content)
                return
        
        # If we couldn't get it from the item, try getting it from the database
        date_item = self.history_table.item(row, 0)
        if date_item:
            report_id = date_item.data(Qt.UserRole + 1)
            try:
                connection = sqlite3.connect("my_mri.db")
                cursor = connection.cursor()
                
                cursor.execute("""
                    SELECT report_content FROM medical_reports 
                    WHERE report_id = ?
                """, (report_id,))
                
                result = cursor.fetchone()
                if result:
                    self.report_viewer.setHtml(result[0])
                    
            except Exception as e:
                print(f"Error loading report: {e}")
            finally:
                connection.close()

from PySide6.QtCore import QSize, QTimer, Qt
from PySide6.QtGui  import QPainter, QFontMetrics
from PySide6.QtWidgets import QLabel


class ScrollingLabel(QLabel):
    def __init__(self, text, parent=None, step_px: int = 1, interval_ms: int = 30):
        super().__init__(parent)

        # store the full text – we never call setText() again
        self._text   = text
        self._offset = 0

        # start a timer that will advance the scrolling offset
        self._timer = QTimer(self)
        self._timer.timeout.connect(self._advance)
        self._timer.start(interval_ms)

        # give the widget a sensible minimum height
        fm = self.fontMetrics()
        self.setMinimumHeight(fm.height() + 4)          # a bit of top/bottom padding
        self.setMinimumWidth(100)                       # so it’s never collapsed
        self.setAlignment(Qt.AlignCenter)               # used only for sizeHint()

    # ------------------------------------------------------------------ #
    #  Two **CRUCIAL** additions                                         #
    # ------------------------------------------------------------------ #
    def sizeHint(self) -> QSize:                         # let the layout know our height
        fm = self.fontMetrics()
        return QSize(fm.horizontalAdvance(self._text), fm.height() + 4)

    def minimumSizeHint(self) -> QSize:                  # idem for minimumSizeHint()
        return self.sizeHint()
    # ------------------------------------------------------------------ #

    def _advance(self):
        """Shift the drawing offset by `step_px` pixels and repaint."""
        self._offset = (self._offset + 1) % (self.fontMetrics().horizontalAdvance(self._text) + 50)
        self.update()

    # Custom paint – draw the text repeatedly so it appears to loop
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setPen(self.palette().windowText().color())
        fm    = self.fontMetrics()
        y     = (self.height() + fm.ascent() - fm.descent()) // 2
        textw = fm.horizontalAdvance(self._text)

        x = -self._offset
        while x < self.width():
            painter.drawText(x, y, self._text)
            x += textw + 50        # gap between repeats





from PySide6.QtCore import QPropertyAnimation, QEasingCurve, QTimer, Qt
from PySide6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                              QFrame, QGroupBox, QTableWidget, QTableWidgetItem,
                              QGraphicsOpacityEffect, QHeaderView, QSizePolicy)
from PySide6.QtCharts import (QChart, QChartView, QPieSeries, QPieSlice, QBarSeries, 
                             QBarSet, QBarCategoryAxis, QValueAxis)
from PySide6.QtGui import (QPainter, QColor, QLinearGradient, QGradient, 
                          QBrush, QFont, QIcon)
import sqlite3

class DashboardDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Medical Dashboard - Statistics")
        self.resize(1000, 700)                # ✅ start size, but user can resize
        self.setMinimumSize(800, 500)         #   (optional safety)
        
        # Initialisations
        self.animations = []
        
        # Style moderne amélioré
        self.setStyleSheet("""
            QDialog {
                background: #f8fafc;
                font-family: 'Segoe UI', Arial, sans-serif;
            }
            QLabel {
                color: #2c3e50;
                font-size: 14px;
            }
            QLabel#title {
                font-size: 22px;
                font-weight: bold;
                color: #1a73e8;
                padding: 10px;
                background: transparent;
            }
            QLabel.card-title {
                font-size: 14px;
                font-weight: bold;
                color: #64748b;
            }
            QLabel.card-value {
                font-size: 28px;
                font-weight: bold;
                color: #1e293b;
                qproperty-alignment: AlignCenter;
            }
            QFrame#statCard {
                background: white;
                border-radius: 12px;
                border: 1px solid #e2e8f0;
                box-shadow: 0 1px 3px rgba(0,0,0,0.1);
            }
            QGroupBox {
                font-size: 16px;
                font-weight: bold;
                color: #1a73e8;
                border: 1px solid #e2e8f0;
                border-radius: 12px;
                margin-top: 10px;
                padding-top: 20px;
                background: white;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 15px;
                padding: 0 5px;
            }
        """)
        
        self.init_ui()
        self.load_data()
        self.setup_animations()
        
    def init_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)
        
        # Header
        header = QLabel("📊 Medical Dashboard")
        header.setObjectName("title")
        header.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(header)
        
        # Stats cards - Horizontal layout
        cards_group = QGroupBox("Key Statistics")
        cards_layout = QHBoxLayout()
        cards_layout.setSpacing(20)
        
        self.patient_card = self.create_stat_card("Total Patients", "patients", "#3b82f6")
        self.doctor_card = self.create_stat_card("Doctors", "doctors", "#10b981")
        self.report_card = self.create_stat_card("Reports", "reports", "#ef4444")
        self.alzheimer_card = self.create_stat_card("Alzheimer Cases", "cases", "#f59e0b")
        self.parkinson_card = self.create_stat_card("Parkinson Cases", "cases", "#8b5cf6")

        
        cards_layout.addWidget(self.patient_card)
        cards_layout.addWidget(self.doctor_card)
        cards_layout.addWidget(self.report_card)
        cards_layout.addWidget(self.alzheimer_card)
        cards_layout.addWidget(self.parkinson_card)
        cards_layout.setStretchFactor(self.patient_card,   1)
        cards_layout.setStretchFactor(self.doctor_card,    1)
        cards_layout.setStretchFactor(self.report_card,    1)
        cards_layout.setStretchFactor(self.alzheimer_card, 1)
        cards_layout.setStretchFactor(self.parkinson_card, 1)
        
        cards_group.setLayout(cards_layout)
        main_layout.addWidget(cards_group)
        
        # Charts - Horizontal layout
        charts_group = QGroupBox("Analyses")
        charts_layout = QHBoxLayout()
        charts_layout.setSpacing(20)
        
        # Pathology chart - 50% width
        pathology_container = QFrame()
        pathology_layout = QVBoxLayout()
        pathology_layout.setContentsMargins(0, 0, 0, 0)
        pathology_label = QLabel("Pathology Distribution")
        pathology_label.setStyleSheet("font-weight: bold; color: #334155; font-size: 14px;")
        pathology_layout.addWidget(pathology_label)
        
        self.pathology_chart = self.create_chart_view()
        pathology_layout.addWidget(self.pathology_chart)
        pathology_container.setLayout(pathology_layout)
        
        # Gender chart - 50% width
        gender_container = QFrame()
        gender_layout = QVBoxLayout()
        gender_layout.setContentsMargins(0, 0, 0, 0)
        gender_label = QLabel("Gender Distribution")
        gender_label.setStyleSheet("font-weight: bold; color: #334155; font-size: 14px;")
        gender_layout.addWidget(gender_label)
        
        self.gender_chart = self.create_chart_view()
        gender_layout.addWidget(self.gender_chart)
        gender_container.setLayout(gender_layout)
        
        charts_layout.addWidget(pathology_container, 1)
        charts_layout.addWidget(gender_container, 1)
        charts_group.setLayout(charts_layout)
        main_layout.addWidget(charts_group, 1)
        
        self.setLayout(main_layout)
        
    def create_stat_card(self, title, description, color):
        card = QFrame()
        card.setObjectName("statCard")
        card.setMinimumHeight(120)            
        card.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        
        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 15, 20, 15)
        layout.setSpacing(6)
        
        # Title
        title_label = QLabel(title)
        title_label.setStyleSheet(f"""
            font-size: 16px; 
            font-weight: bold;
            color: {color};
            border-bottom: 1px solid #e2e8f0;
            padding-bottom: 5px;
        """)
        layout.addWidget(title_label)
        
        # Value
        value_label = QLabel("0")
        value_label.setObjectName("card-value")
        layout.addWidget(value_label, 1)
        
        # Description
        desc_label = ScrollingLabel(f"Total number of {description}")
        desc_label.setObjectName("card-title")
        layout.addWidget(desc_label)
        desc_label.setAlignment(Qt.AlignCenter)
   
        
        card.setLayout(layout)
        
        # Animation setup
        effect = QGraphicsOpacityEffect(card)
        card.setGraphicsEffect(effect)
        effect.setOpacity(0)
        
        anim = QPropertyAnimation(effect, b"opacity")
        anim.setDuration(800)
        anim.setStartValue(0)
        anim.setEndValue(1)
        anim.setEasingCurve(QEasingCurve.OutBack)
        self.animations.append(anim)
        
        return card
    
    
    def create_chart_view(self):
        chart_view = QChartView()
        chart_view.setRenderHint(QPainter.Antialiasing)
        chart_view.setMinimumHeight(250)
        chart_view.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        
        chart = QChart()
        chart.setBackgroundBrush(QBrush(QColor("transparent")))
        chart.setAnimationOptions(QChart.SeriesAnimations)
        chart.legend().setVisible(True)
        chart.legend().setAlignment(Qt.AlignBottom)
        chart.legend().setFont(QFont("Segoe UI", 9))
        
        chart_view.setChart(chart)
        return chart_view
        
    def setup_animations(self):
        for i, anim in enumerate(self.animations):
            QTimer.singleShot(i * 150, anim.start)
            
    def load_data(self):
        try:
            conn = sqlite3.connect("my_mri.db")
            cursor = conn.cursor()
            
            # Count data
            cursor.execute("SELECT COUNT(*) FROM patient_ad")
            self.patient_card.findChild(QLabel, "card-value").setText(str(cursor.fetchone()[0]))
            
            cursor.execute("SELECT COUNT(*) FROM doctors")
            self.doctor_card.findChild(QLabel, "card-value").setText(str(cursor.fetchone()[0]))
            
            cursor.execute("SELECT COUNT(*) FROM medical_reports")
            self.report_card.findChild(QLabel, "card-value").setText(str(cursor.fetchone()[0]))
            
            cursor.execute("SELECT COUNT(*) FROM patient_ad WHERE pathology LIKE '%Alzheimer%'")
            self.alzheimer_card.findChild(QLabel, "card-value").setText(str(cursor.fetchone()[0]))
            
            cursor.execute("SELECT COUNT(*) FROM patient_ad WHERE pathology LIKE '%Parkinson%'")
            self.parkinson_card.findChild(QLabel, "card-value").setText(str(cursor.fetchone()[0]))

            # Pathology pie chart
            cursor.execute("""
                SELECT 
                    CASE 
                        WHEN pathology LIKE '%Alzheimer%' THEN 'Alzheimer'
                        WHEN pathology LIKE '%MCI%' THEN 'MCI'
                        WHEN pathology IS NULL THEN 'Non spécifié'
                        ELSE pathology
                    END as pathology_group,
                    COUNT(*) as count
                FROM patient_ad
                GROUP BY pathology_group
            """)
            
            pie_series = QPieSeries()
            colors = ["#3b82f6", "#10b981", "#ef4444", "#f59e0b", "#8b5cf6"]
            
            for i, (pathology, count) in enumerate(cursor.fetchall()):
                slice = pie_series.append(f"{pathology} ({count})", count)
                slice.setColor(QColor(colors[i % len(colors)]))
                slice.setLabelVisible(True)
                slice.setLabelPosition(QPieSlice.LabelOutside)
                slice.setLabelArmLengthFactor(0.2)
                
            chart = self.pathology_chart.chart()
            chart.removeAllSeries()
            chart.addSeries(pie_series)
            chart.setTitle("")
            chart.setContentsMargins(-10, -10, -10, -10)
            
            # Gender bar chart
            cursor.execute("""
                SELECT 
                    CASE 
                        WHEN gender = 'Male' THEN 'Hommes'
                        WHEN gender = 'Female' THEN 'Femmes'
                        ELSE 'Autre'
                    END as gender_group,
                    COUNT(*) as count
                FROM patient_ad
                WHERE gender IS NOT NULL
                GROUP BY gender_group
            """)
            
            bar_series = QBarSeries()
            bar_series.setLabelsVisible(True)
            bar_series.setLabelsPosition(QBarSeries.LabelsCenter)
            
            genders = {'Hommes': QBarSet("Hommes"), 'Femmes': QBarSet("Femmes")}
            colors = {"Hommes": "#3b82f6", "Femmes": "#ec4899"}
            
            for gender, count in cursor.fetchall():
                if gender in genders:
                    genders[gender].append(count)
                    genders[gender].setColor(QColor(colors[gender]))
                    genders[gender].setLabel(f"{gender}: {count}")
            
            for bar_set in genders.values():
                bar_series.append(bar_set)
            
            chart = self.gender_chart.chart()
            chart.removeAllSeries()
            chart.addSeries(bar_series)
            chart.setTitle("")
            chart.setContentsMargins(-10, -10, -10, -10)
            
            # Axes setup for gender chart
            axis_x = QBarCategoryAxis()
            axis_x.append("Genre")
            axis_x.setLabelsFont(QFont("Segoe UI", 10))
            
            axis_y = QValueAxis()
            max_count = max([bar_set.at(0) for bar_set in genders.values()], default=0)
            axis_y.setRange(0, max_count * 1.2)
            axis_y.setLabelsFont(QFont("Segoe UI", 9))
            
            chart.setAxisX(axis_x, bar_series)
            chart.setAxisY(axis_y, bar_series)
            
        except Exception as e:
            print(f"Database error: {e}")
        finally:
            conn.close()