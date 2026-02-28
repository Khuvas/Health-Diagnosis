
import sys
import json
import os
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QPushButton, QLabel, QTextEdit, 
                             QCheckBox, QScrollArea, QMessageBox, QGridLayout,
                             QStackedWidget)  # Added QStackedWidget
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

# Load JSON database
def load_disease_database():
    file_path = 'disease_database.json'
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            print(f"[OK] JSON loaded successfully! Total diseases: {len(data['diseases'])}")
            return {disease['name']: disease for disease in data['diseases']}
    except FileNotFoundError:
        print(f"[ERROR] File not found at: {os.path.abspath(file_path)}")
        QMessageBox.critical(None, "Error", f"File '{file_path}' tidak ditemukan!")
        sys.exit()
    except json.JSONDecodeError as e:
        print(f"[ERROR] JSON decode error: {e}")
        QMessageBox.critical(None, "Error", f"Format JSON tidak valid!")
        sys.exit()
    except Exception as e:
        print(f"[ERROR] Unexpected error: {e}")
        QMessageBox.critical(None, "Error", f"Error loading database: {e}")
        sys.exit()

DISEASE_DATABASE = load_disease_database()

class WelcomeScreen(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.main_window = parent
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(50, 50, 50, 50)
        
        # Judul
        title = QLabel("SISTEM DIAGNOSIS KESEHATAN")
        title_font = QFont()
        title_font.setPointSize(24)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # Welcome message
        welcome_msg = QLabel("Selamat Datang!")
        welcome_font = QFont()
        welcome_font.setPointSize(18)
        welcome_msg.setFont(welcome_font)
        welcome_msg.setAlignment(Qt.AlignCenter)
        layout.addWidget(welcome_msg)
        
        # Deskripsi
        description = QLabel(
            "Program ini akan membantu Anda mendiagnosis kondisi kesehatan\n"
            "berdasarkan gejala-gejala yang Anda alami.\n\n"
            f"Database: {len(DISEASE_DATABASE)} Penyakit dari Seluruh Dunia\n\n"
            "PENTING: Gunakan hanya untuk referensi awal.\n"
            "Konsultasi dengan dokter untuk diagnosis yang akurat!"
        )
        desc_font = QFont()
        desc_font.setPointSize(12)
        description.setFont(desc_font)
        description.setAlignment(Qt.AlignCenter)
        layout.addWidget(description)
        
        layout.addSpacing(40)
        
        # Tombol Mulai
        btn_start = QPushButton("MULAI DIAGNOSIS")
        btn_start_font = QFont()
        btn_start_font.setPointSize(14)
        btn_start_font.setBold(True)
        btn_start.setFont(btn_start_font)
        btn_start.setMinimumHeight(60)
        btn_start.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        """)
        btn_start.clicked.connect(self.main_window.go_to_diagnosis)
        layout.addWidget(btn_start)
        
        layout.addStretch()
        
        self.setLayout(layout)

class DiagnosisScreen(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.main_window = parent
        self.selected_symptoms = []
        self.init_ui()
    
    def init_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # Judul
        title = QLabel("PILIH GEJALA YANG ANDA ALAMI")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title.setFont(title_font)
        main_layout.addWidget(title)
        
        # Instruksi
        instruction = QLabel("Centang semua gejala yang Anda rasakan:")
        instruction_font = QFont()
        instruction_font.setPointSize(11)
        instruction.setFont(instruction_font)
        main_layout.addWidget(instruction)
        
        # Scroll area untuk checkbox gejala
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setStyleSheet("QScrollArea { border: 1px solid #ddd; border-radius: 5px; }")
        
        scroll_widget = QWidget()
        scroll_layout = QVBoxLayout()
        scroll_layout.setSpacing(10)
        scroll_layout.setContentsMargins(10, 10, 10, 10)
        
        # Kumpulkan semua gejala
        all_symptoms = set()
        for disease_info in DISEASE_DATABASE.values():
            all_symptoms.update(disease_info["symptoms"])
        
        all_symptoms = sorted(list(all_symptoms))
        
        self.symptom_checkboxes = {}
        
        # Buat checklist
        grid_layout = QGridLayout()
        grid_layout.setSpacing(12)
        
        row = 0
        col = 0
        
        for symptom in all_symptoms:
            checkbox = QCheckBox(f"[ ] {symptom.capitalize()}")
            checkbox.setFont(QFont("Arial", 10))
            checkbox.stateChanged.connect(lambda state, s=symptom: self.update_symptoms(s, state))
            grid_layout.addWidget(checkbox, row, col)
            self.symptom_checkboxes[symptom] = checkbox
            
            col += 1
            if col > 1: 
                col = 0
                row += 1
        
        scroll_layout.addLayout(grid_layout)
        scroll_layout.addStretch()
        
        scroll_widget.setLayout(scroll_layout)
        scroll_area.setWidget(scroll_widget)
        main_layout.addWidget(scroll_area, 1)
        
        main_layout.addSpacing(10)
        
        # Tombol
        button_layout = QHBoxLayout()
        
        btn_diagnose = QPushButton("DIAGNOSE")
        btn_diagnose_font = QFont()
        btn_diagnose_font.setPointSize(12)
        btn_diagnose_font.setBold(True)
        btn_diagnose.setFont(btn_diagnose_font)
        btn_diagnose.setMinimumHeight(45)
        btn_diagnose.setStyleSheet("""
            QPushButton {
                background-color: #2196F3;
                color: white;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #0b7dda;
            }
            QPushButton:pressed {
                background-color: #0056b3;
            }
        """)
        btn_diagnose.clicked.connect(self.diagnose)
        button_layout.addWidget(btn_diagnose)
        
        btn_back = QPushButton("KEMBALI")
        btn_back_font = QFont()
        btn_back_font.setPointSize(12)
        btn_back.setFont(btn_back_font)
        btn_back.setMinimumHeight(45)
        btn_back.setStyleSheet("""
            QPushButton {
                background-color: #f44336;
                color: white;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #da190b;
            }
            QPushButton:pressed {
                background-color: #ba0000;
            }
        """)
        btn_back.clicked.connect(self.main_window.go_to_welcome)
        button_layout.addWidget(btn_back)
        
        btn_clear = QPushButton("HAPUS SEMUA")
        btn_clear_font = QFont()
        btn_clear_font.setPointSize(12)
        btn_clear.setFont(btn_clear_font)
        btn_clear.setMinimumHeight(45)
        btn_clear.setStyleSheet("""
            QPushButton {
                background-color: #FF9800;
                color: white;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #e68900;
            }
            QPushButton:pressed {
                background-color: #cc7700;
            }
        """)
        btn_clear.clicked.connect(self.clear_all)
        button_layout.addWidget(btn_clear)
        
        main_layout.addLayout(button_layout)
        
        self.setLayout(main_layout)
    
    def update_symptoms(self, symptom, state):
        if state == Qt.Checked:
            if symptom not in self.selected_symptoms:
                self.selected_symptoms.append(symptom)
        else:
            if symptom in self.selected_symptoms:
                self.selected_symptoms.remove(symptom)
    
    def clear_all(self):
        for checkbox in self.symptom_checkboxes.values():
            checkbox.setChecked(False)
        self.selected_symptoms = []
    
    def diagnose(self):
        if not self.selected_symptoms:
            QMessageBox.warning(self, "Peringatan", "Silakan pilih setidaknya satu gejala terlebih dahulu!")
            return
        
        # Hitung skor kecocokan untuk setiap penyakit
        disease_scores = {}
        selected_symptoms_set = set(self.selected_symptoms)
        
        for disease, info in DISEASE_DATABASE.items():
            disease_symptoms = set(info["symptoms"])
            
            # Calculate matched symptoms
            matched = selected_symptoms_set & disease_symptoms
            
            if not matched:
                continue
            
            # Calculate precision
            precision = len(matched) / len(selected_symptoms_set) if selected_symptoms_set else 0
            
            # Calculate recall
            recall = len(matched) / len(disease_symptoms) if disease_symptoms else 0

            score = (2 * precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
            
            disease_scores[disease] = {
                'matched_count': len(matched),
                'matched_symptoms': matched,
                'precision': precision * 100,
                'recall': recall * 100,
                'score': score * 100,
                'total_disease_symptoms': len(disease_symptoms)
            }
        
        # Sort by score
        sorted_diseases = sorted(disease_scores.items(), key=lambda x: x[1]['score'], reverse=True)
        
        if sorted_diseases:
            self.main_window.show_results(sorted_diseases)
        else:
            QMessageBox.information(self, "Info", 
                "Gejala yang Anda masukkan tidak cocok dengan database penyakit.\n"
                "Silakan konsultasi dengan dokter untuk diagnosis lebih lanjut.")

class ResultScreen(QWidget):
    def __init__(self, matched_diseases, disease_db, main_window):
        super().__init__()
        self.matched_diseases = matched_diseases
        self.disease_db = disease_db
        self.main_window = main_window
        self.current_disease_index = 0
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Judul
        title = QLabel("HASIL DIAGNOSIS")
        title_font = QFont()
        title_font.setPointSize(18)
        title_font.setBold(True)
        title.setFont(title_font)
        layout.addWidget(title)
        
        # Info nomor penyakit
        self.info_label = QLabel()
        self.info_label.setFont(QFont("Arial", 11))
        self.info_label.setStyleSheet("background-color: #e8f5e9; padding: 8px; border-radius: 5px;")
        layout.addWidget(self.info_label)
        
        # Scroll area untuk hasil
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setStyleSheet("QScrollArea { border: 1px solid #ddd; border-radius: 5px; }")
        
        self.result_widget = QWidget()
        self.result_layout = QVBoxLayout()
        self.result_layout.setSpacing(20)
        
        self.result_widget.setLayout(self.result_layout)
        scroll_area.setWidget(self.result_widget)
        layout.addWidget(scroll_area, 1)
        
        # CATATAN PENTING di bawah
        warning = QLabel(
            "CATATAN PENTING:\n"
            "Hasil diagnosis ini hanya untuk referensi awal dan BUKAN diagnosis medis yang akurat.\n"
            "Silakan segera konsultasi kembali ke dokter profesional untuk diagnosis yang lebih tepat dan akurat."
        )
        warning.setStyleSheet("""
            color: #d32f2f;
            font-weight: bold;
            background-color: #ffebee;
            padding: 12px;
            border-radius: 5px;
            border: 2px solid #d32f2f;
        """)
        warning.setWordWrap(True)
        warning.setFont(QFont("Arial", 10))
        layout.addWidget(warning)
        
        layout.addSpacing(10)
        
        # Tombol navigasi dan selesai
        button_layout = QHBoxLayout()
        
        self.btn_prev = QPushButton("< SEBELUMNYA")
        self.btn_prev.setFont(QFont("Arial", 11))
        self.btn_prev.setMinimumHeight(45)
        self.btn_prev.setStyleSheet("""
            QPushButton {
                background-color: #FF9800;
                color: white;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #e68900;
            }
        """)
        self.btn_prev.clicked.connect(self.show_previous)
        button_layout.addWidget(self.btn_prev)
        
        self.btn_next = QPushButton("BERIKUTNYA >")
        self.btn_next.setFont(QFont("Arial", 11))
        self.btn_next.setMinimumHeight(45)
        self.btn_next.setStyleSheet("""
            QPushButton {
                background-color: #FF9800;
                color: white;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #e68900;
            }
        """)
        self.btn_next.clicked.connect(self.show_next)
        button_layout.addWidget(self.btn_next)
        
        btn_finish = QPushButton("SELESAI")
        btn_finish.setFont(QFont("Arial", 11))
        btn_finish.setMinimumHeight(45)
        btn_finish.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        """)
        btn_finish.clicked.connect(self.finish)
        button_layout.addWidget(btn_finish)
        
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
        self.setWindowTitle("Hasil Diagnosis - Sistem Diagnosis Kesehatan")
        self.setGeometry(100, 100, 900, 700)
        
        # Tampilkan penyakit pertama
        self.display_disease()
    
    def display_disease(self):
        # Bersihkan layout sebelumnya
        while self.result_layout.count():
            item = self.result_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        
        # Ambil penyakit yang sekarang ditampilkan
        disease, scores = self.matched_diseases[self.current_disease_index]
        disease_info = self.disease_db[disease]
        
        # Update info label
        self.info_label.setText(
            f"Menampilkan penyakit {self.current_disease_index + 1} dari {len(self.matched_diseases)}"
        )
        
        # Nama Penyakit
        disease_title = QLabel(disease.upper())
        disease_title_font = QFont()
        disease_title_font.setPointSize(20)
        disease_title_font.setBold(True)
        disease_title.setFont(disease_title_font)
        disease_title.setAlignment(Qt.AlignCenter)
        disease_title.setStyleSheet("color: #2196F3; background-color: #e3f2fd; padding: 15px; border-radius: 5px;")
        self.result_layout.addWidget(disease_title)
        
        # Skor diagnosis
        score_text = f"""
SKOR KECOCOKAN:
• Tingkat Kecocokan Keseluruhan: {scores['score']:.1f}%
• Gejala Cocok: {scores['matched_count']} dari {scores['total_disease_symptoms']}
• Presisi (selected yang cocok): {scores['precision']:.1f}%
• Recall (gejala penyakit terdeteksi): {scores['recall']:.1f}%
"""
        score_label = QLabel(score_text)
        score_label.setFont(QFont("Arial", 10))
        score_label.setStyleSheet("background-color: #fff3e0; padding: 10px; border-radius: 5px; border-left: 4px solid #ff9800;")
        self.result_layout.addWidget(score_label)
        
        # Detail Penyakit
        detail_text = f"""
INFORMASI PENYAKIT:

Kategori: {disease_info.get('category', 'N/A')}
Tingkat Keparahan: {disease_info.get('severity', 'N/A').upper()}
Durasi Penyakit: {disease_info.get('duration', 'N/A')}

---------------------------------------------

GEJALA-GEJALA YANG COCOK DENGAN ANDA:
{', '.join([g.capitalize() for g in scores['matched_symptoms']])}

GEJALA LAIN DARI PENYAKIT INI:
{', '.join([g.capitalize() for g in disease_info['symptoms'] if g not in scores['matched_symptoms']])}

---------------------------------------------

PENGOBATAN YANG DIREKOMENDASIKAN:
{disease_info.get('treatment', 'Konsultasi dokter')}

---------------------------------------------

PENCEGAHAN:
{disease_info.get('prevention', 'Hindari faktor risiko')}

---------------------------------------------

KEMUNGKINAN KOMPLIKASI:
{disease_info.get('complications', 'Bervariasi')}
"""
        
        detail_label = QLabel(detail_text)
        detail_label.setWordWrap(True)
        detail_label.setFont(QFont("Arial", 10))
        detail_label.setStyleSheet("background-color: #fafafa; padding: 15px; border-radius: 5px; border: 1px solid #ddd;")
        self.result_layout.addWidget(detail_label)
        
        # Kontrol tombol navigasi
        self.btn_prev.setEnabled(self.current_disease_index > 0)
        self.btn_next.setEnabled(self.current_disease_index < len(self.matched_diseases) - 1)
    
    def show_previous(self):
        if self.current_disease_index > 0:
            self.current_disease_index -= 1
            self.display_disease()
    
    def show_next(self):
        if self.current_disease_index < len(self.matched_diseases) - 1:
            self.current_disease_index += 1
            self.display_disease()
    
    def finish(self):
        self.close()
        self.main_window.show()  # Show main window again
        self.main_window.go_to_welcome()  # Reset to welcome screen

class HealthDiagnosisApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sistem Diagnosis Kesehatan")
        self.setGeometry(100, 100, 900, 700)
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f5f5f5;
            }
        """)
        
        # Create stacked widget for screen management
        self.stacked_widget = QStackedWidget()
        self.setCentralWidget(self.stacked_widget)
        
        # Initialize screens (create once, reuse)
        self.welcome_screen = WelcomeScreen(self)
        self.diagnosis_screen = DiagnosisScreen(self)
        
        # Add to stacked widget
        self.stacked_widget.addWidget(self.welcome_screen)
        self.stacked_widget.addWidget(self.diagnosis_screen)
        
        # Result screen will be created dynamically
        self.result_screen = None
    
    def go_to_welcome(self):
        self.stacked_widget.setCurrentIndex(0)
        self.show()  # Ensure main window is visible
    
    def go_to_diagnosis(self):
        self.stacked_widget.setCurrentIndex(1)
    
    def show_results(self, matched_diseases):
        # Create result screen with data
        self.result_screen = ResultScreen(matched_diseases, DISEASE_DATABASE, self)
        self.result_screen.show()

def main():
    app = QApplication(sys.argv)
    window = HealthDiagnosisApp()
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()