from PySide6.QtWidgets import (QApplication, QMainWindow, QLabel, QLineEdit, 
                              QPushButton, QVBoxLayout, QWidget, QFrame, 
                              QMessageBox, QHBoxLayout, QSpacerItem, QSizePolicy)
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QLinearGradient, QPainter, QFont, QIcon
import sys
import sqlite3

class GlassFrame(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)
        
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Glass effect with gradient
        gradient = QLinearGradient(0, 0, self.width(), self.height())
        gradient.setColorAt(0, QColor(30, 136, 229, 180))  # Blue
        gradient.setColorAt(1, QColor(3, 155, 229, 180))  # Lighter blue
        
        painter.setBrush(gradient)
        painter.setPen(Qt.NoPen)
        painter.drawRoundedRect(self.rect(), 15, 15)

class ModernLogin(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("NEURODET - Login")
        self.setFixedSize(800, 600)
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)
        
        # Main widget with gradient background
        self.main_widget = QWidget(self)
        self.main_widget.setObjectName("mainWidget")
        self.setCentralWidget(self.main_widget)
        
        # Gradient background
        self.main_widget.setStyleSheet("""
            #mainWidget {
                background: qlineargradient(
                    spread:pad, x1:0, y1:0, x2:1, y2:1, 
                    stop:0 rgba(12, 32, 61, 1), 
                    stop:1 rgba(30, 136, 229, 1)
                );
                border-radius: 15px;
            }
        """)
        
        # Main layout
        self.main_layout = QVBoxLayout(self.main_widget)
        self.main_layout.setContentsMargins(40, 40, 40, 40)
        self.main_layout.setSpacing(0)
        
        # Header section with close button
        self.header_layout = QHBoxLayout()
        self.header_layout.addStretch()
        
        self.close_button = QPushButton()
        self.close_button.setIcon(QIcon("icons/close-x.svg"))
        self.close_button.setFlat(True)
        self.close_button.setFixedSize(30, 30)
        self.close_button.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: white;
                border: none;
                border-radius: 15px;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 0.2);
            }
        """)
        self.close_button.clicked.connect(self.close)
        self.header_layout.addWidget(self.close_button)
        
        self.main_layout.addLayout(self.header_layout)
        
        # Add vertical spacer
        self.main_layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))
        
        # App title
        self.title_label = QLabel("NEURODET")
        self.title_label.setAlignment(Qt.AlignCenter)
        self.title_label.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 48px;
                font-weight: bold;
                text-transform: uppercase;
                letter-spacing: 5px;
                margin-bottom: 5px;
            }
        """)
        self.main_layout.addWidget(self.title_label)
        
        # Subtitle
        self.subtitle_label = QLabel("Alzheimer & Parkinson Detection System")
        self.subtitle_label.setAlignment(Qt.AlignCenter)
        self.subtitle_label.setStyleSheet("""
            QLabel {
                color: rgba(255, 255, 255, 0.8);
                font-size: 16px;
                font-weight: medium;
                letter-spacing: 2px;
                margin-bottom: 40px;
            }
        """)
        self.main_layout.addWidget(self.subtitle_label)
        
        # Glass frame for login form
        self.glass_frame = GlassFrame()
        self.glass_frame.setFixedSize(400, 320)
        
        # Form layout inside glass frame
        self.form_layout = QVBoxLayout(self.glass_frame)
        self.form_layout.setContentsMargins(40, 40, 40, 40)
        self.form_layout.setSpacing(10)
        
        # Email field
        self.email_label = QLabel("Email:")
        self.email_label.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 14px;
                font-weight: medium;
                margin-bottom: 5px;
            }
        """)
        
        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Enter your email")
        self.email_input.setMinimumHeight(45)
        self.email_input.setStyleSheet("""
            QLineEdit {
                background-color: rgba(255, 255, 255, 0.2);
                border: 1px solid rgba(255, 255, 255, 0.3);
                border-radius: 8px;
                padding: 12px 15px;
                color: white;
                font-size: 14px;
            }
            QLineEdit:focus {
                border: 1px solid rgba(255, 255, 255, 0.6);
                background-color: rgba(255, 255, 255, 0.3);
            }
        """)
        
        # Password field
        self.password_label = QLabel("Password:")
        self.password_label.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 14px;
                font-weight: medium;
                margin-bottom: 5px;
            }
        """)
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter your password")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setMinimumHeight(45)
        self.password_input.setStyleSheet("""
            QLineEdit {
                background-color: rgba(255, 255, 255, 0.2);
                border: 1px solid rgba(255, 255, 255, 0.3);
                border-radius: 8px;
                padding: 12px 15px;
                color: white;
                font-size: 14px;
            }
            QLineEdit:focus {
                border: 1px solid rgba(255, 255, 255, 0.6);
                background-color: rgba(255, 255, 255, 0.3);
            }
        """)
        
        # Login button
        self.login_button = QPushButton("LOGIN")
        self.login_button.setCursor(Qt.PointingHandCursor)
        self.login_button.setMinimumHeight(50)
        self.login_button.setStyleSheet("""
            QPushButton {
                background-color: #1E88E5;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 0px;
                font-size: 16px;
                font-weight: bold;
                text-transform: uppercase;
            }
            QPushButton:hover {
                background-color: #1976D2;
            }
            QPushButton:pressed {
                background-color: #1565C0;
            }
        """)
        
        # Add widgets to form layout
        self.form_layout.addWidget(self.email_label)
        self.form_layout.addWidget(self.email_input)
        self.form_layout.addWidget(self.password_label)
        self.form_layout.addWidget(self.password_input)
        self.form_layout.addWidget(self.login_button)
        
        # Center the glass frame
        self.main_layout.addWidget(self.glass_frame, alignment=Qt.AlignCenter)
        
        # Add vertical spacer
        self.main_layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))
        
        # Connect signals
        self.login_button.clicked.connect(self.authenticate)
    
    def authenticate(self):
        email = self.email_input.text().strip()
        password = self.password_input.text().strip()
        
        if not email:
            QMessageBox.warning(self, "Error", "Please enter your email")
            self.email_input.setFocus()
            return
        
        if not password:
            QMessageBox.warning(self, "Error", "Please enter your password")
            self.password_input.setFocus()
            return
        
        try:
            connection = sqlite3.connect("my_mri.db")
            cursor = connection.cursor()
            
            cursor.execute("""
                SELECT user_id, role FROM users 
                WHERE email = ? AND password = ?
            """, (email, password))
            
            user = cursor.fetchone()
            
            if user:
                user_id, role = user
                self.close()
                self.launch_main_app(role)  # Pass the role to main app
            else:
                QMessageBox.warning(self, "Error", "Invalid email or password")
            
            connection.close()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Database error: {str(e)}")

    def launch_main_app(self, role):
        app = QApplication.instance()
        if app is None:
            app = QApplication(sys.argv)
        from frontpage import MysideBar  
        self.window = MysideBar(role)  # Pass role to MysideBar
        self.window.show()
        

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.old_pos = event.globalPosition().toPoint()
    
    def mouseMoveEvent(self, event):
        if hasattr(self, 'old_pos'):
            delta = event.globalPosition().toPoint() - self.old_pos
            self.move(self.pos() + delta)
            self.old_pos = event.globalPosition().toPoint()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    login = ModernLogin()
    login.show()
    sys.exit(app.exec())