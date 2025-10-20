# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'patientdialog.ui'
##
## Created by: Qt User Interface Compiler version 6.7.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QDateTimeEdit,
    QDialog, QFrame, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QVBoxLayout,
    QWidget, QMessageBox)

import sqlite3
from datetime import datetime

class Ui_Dialog(QDialog):
    def __init__(self, parent=None) : 
        super().__init__(parent)

        self.resize(537, 386)
        self.setStyleSheet(u"QDialog {\n"
"    background-color: #fff;\n"
"}\n"
"\n"
"QLineEdit {\n"
"    border: 1px solid gray;\n"
"    border-radius: 6px;\n"
"    padding-left: 15px;\n"
"    height: 35px;\n"
"}\n"
"\n"
"QDateEdit {\n"
"    border: 1px solid white;\n"
"    border-top-left-radius: 6px;  /* Radius for top-left corner */\n"
"    border-bottom-left-radius: 6px;  /* Radius for bottom-left corner */\n"
"    padding-left: 15px;\n"
"    height: 35px;\n"
"    background-color: #000;\n"
"    color: #fff;\n"
"    font-weight: bold;\n"
"    selection-background-color: #2980B9;\n"
"}\n"
"\n"
"QDateTimeEdit {\n"
"    border: 1px solid gray;\n"
"    border-top-left-radius: 8px;  /* Radius for top-left corner */\n"
"    border-bottom-left-radius: 8px;  /* Radius for bottom-left corner */\n"
"    padding-left: 12px;\n"
"    height: 35px;\n"
"}\n"
"\n"
"QComboBox {\n"
"    border: 2px solid white;\n"
"    border-top-left-radius: 8px;  /* Radius for top-left corner */\n"
"    border-bottom-left-radius: 8px;  /* Radius for bottom-left corn"
                        "er */\n"
"    selection-background-color: #2980B9;\n"
"    color: #fff;\n"
"    padding-left: 15px;\n"
"    font-weight: bold;\n"

"    selection-background-color: #2980B9;\n"
"}\n"
"")
        self.line = QFrame(self)
        self.line.setObjectName(u"line")
        self.line.setGeometry(QRect(0, 60, 561, 20))
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)
        self.label = QLabel(self)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(30, 20, 231, 31))
        font = QFont()
        font.setFamilies([u"MS Shell Dlg 2"])
        font.setPointSize(20)
        font.setBold(True)
        self.label.setFont(font)
        self.layoutWidget = QWidget(self)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.layoutWidget.setGeometry(QRect(20, 240, 491, 71))
        self.horizontalLayout = QHBoxLayout(self.layoutWidget)
        self.horizontalLayout.setSpacing(15)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.label_6 = QLabel(self.layoutWidget)
        self.label_6.setObjectName(u"label_6")
        font1 = QFont()
        font1.setFamilies([u"Arial"])
        font1.setPointSize(12)
        self.label_6.setFont(font1)

        self.verticalLayout_5.addWidget(self.label_6)

        self.phone_lineEdit_5 = QLineEdit(self.layoutWidget)
        self.phone_lineEdit_5.setObjectName(u"phone_lineEdit_5")
        self.phone_lineEdit_5.setMinimumSize(QSize(0, 31))
        self.phone_lineEdit_5.setMaximumSize(QSize(16777215, 31))

        self.verticalLayout_5.addWidget(self.phone_lineEdit_5)


        self.horizontalLayout.addLayout(self.verticalLayout_5)

        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.label_8 = QLabel(self.layoutWidget)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setFont(font1)

        self.verticalLayout_7.addWidget(self.label_8)

        self.age_lineEdit_7 = QLineEdit(self.layoutWidget)
        self.age_lineEdit_7.setObjectName(u"age_lineEdit_7")
        self.age_lineEdit_7.setMinimumSize(QSize(0, 31))
        self.age_lineEdit_7.setMaximumSize(QSize(16777215, 31))

        self.verticalLayout_7.addWidget(self.age_lineEdit_7)


        self.horizontalLayout.addLayout(self.verticalLayout_7)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label_11 = QLabel(self.layoutWidget)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setFont(font1)

        self.verticalLayout_2.addWidget(self.label_11)

        self.type_patient_comboBox_2 = QComboBox(self.layoutWidget)
        self.type_patient_comboBox_2.addItem("")
        self.type_patient_comboBox_2.addItem("")
        self.type_patient_comboBox_2.setObjectName(u"type_patient_comboBox_2")
        self.type_patient_comboBox_2.setMinimumSize(QSize(150, 31))
        self.type_patient_comboBox_2.setMaximumSize(QSize(150, 31))

        self.verticalLayout_2.addWidget(self.type_patient_comboBox_2)


        self.horizontalLayout.addLayout(self.verticalLayout_2)

        self.layoutWidget1 = QWidget(self)
        self.layoutWidget1.setObjectName(u"layoutWidget1")
        self.layoutWidget1.setGeometry(QRect(20, 160, 491, 71))
        self.horizontalLayout_2 = QHBoxLayout(self.layoutWidget1)
        self.horizontalLayout_2.setSpacing(15)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label_7 = QLabel(self.layoutWidget1)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setFont(font1)

        self.verticalLayout.addWidget(self.label_7)

        self.gender_comboBox = QComboBox(self.layoutWidget1)
        self.gender_comboBox.addItem("")
        self.gender_comboBox.addItem("")
        self.gender_comboBox.setObjectName(u"gender_comboBox")
        self.gender_comboBox.setMinimumSize(QSize(0, 31))
        self.gender_comboBox.setMaximumSize(QSize(16777215, 31))

        self.verticalLayout.addWidget(self.gender_comboBox)


        self.horizontalLayout_2.addLayout(self.verticalLayout)

        self.verticalLayout_8 = QVBoxLayout()
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.label_10 = QLabel(self.layoutWidget1)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setFont(font1)

        self.verticalLayout_8.addWidget(self.label_10)

        self.dateofbirth_dateEdit = QDateEdit(self.layoutWidget1)
        self.dateofbirth_dateEdit.setObjectName(u"dateofbirth_dateEdit")
        self.dateofbirth_dateEdit.setMinimumSize(QSize(0, 31))
        self.dateofbirth_dateEdit.setMaximumSize(QSize(16777215, 31))
        self.dateofbirth_dateEdit.setStyleSheet(u"border : 1px solid white;")

        self.verticalLayout_8.addWidget(self.dateofbirth_dateEdit)


        self.horizontalLayout_2.addLayout(self.verticalLayout_8)

        self.verticalLayout_6 = QVBoxLayout()
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.label_9 = QLabel(self.layoutWidget1)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setFont(font1)

        self.verticalLayout_6.addWidget(self.label_9)

        self.lastvisite_dateTimeEdit = QDateTimeEdit(self.layoutWidget1)
        self.lastvisite_dateTimeEdit.setObjectName(u"lastvisite_dateTimeEdit")
        self.lastvisite_dateTimeEdit.setMinimumSize(QSize(0, 31))
        self.lastvisite_dateTimeEdit.setMaximumSize(QSize(16777215, 31))

        self.verticalLayout_6.addWidget(self.lastvisite_dateTimeEdit)


        self.horizontalLayout_2.addLayout(self.verticalLayout_6)

        self.layoutWidget2 = QWidget(self)
        self.layoutWidget2.setObjectName(u"layoutWidget2")
        self.layoutWidget2.setGeometry(QRect(20, 80, 491, 71))
        self.horizontalLayout_3 = QHBoxLayout(self.layoutWidget2)
        self.horizontalLayout_3.setSpacing(15)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.label_5 = QLabel(self.layoutWidget2)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setFont(font1)

        self.verticalLayout_4.addWidget(self.label_5)

        self.name_lineEdit_4 = QLineEdit(self.layoutWidget2)
        self.name_lineEdit_4.setObjectName(u"name_lineEdit_4")
        self.name_lineEdit_4.setMinimumSize(QSize(0, 31))
        self.name_lineEdit_4.setMaximumSize(QSize(16777215, 31))

        self.verticalLayout_4.addWidget(self.name_lineEdit_4)


        self.horizontalLayout_3.addLayout(self.verticalLayout_4)

        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.label_4 = QLabel(self.layoutWidget2)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setFont(font1)

        self.verticalLayout_3.addWidget(self.label_4)

        self.email_lineEdit_3 = QLineEdit(self.layoutWidget2)
        self.email_lineEdit_3.setObjectName(u"email_lineEdit_3")
        self.email_lineEdit_3.setMinimumSize(QSize(0, 31))
        self.email_lineEdit_3.setMaximumSize(QSize(16777215, 31))

        self.verticalLayout_3.addWidget(self.email_lineEdit_3)


        self.horizontalLayout_3.addLayout(self.verticalLayout_3)

        self.layoutWidget3 = QWidget(self)
        self.layoutWidget3.setObjectName(u"layoutWidget3")
        self.layoutWidget3.setGeometry(QRect(230, 330, 281, 41))
        self.horizontalLayout_4 = QHBoxLayout(self.layoutWidget3)
        self.horizontalLayout_4.setSpacing(15)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.save_patient = QPushButton(self.layoutWidget3)
        self.save_patient.setObjectName(u"save_patient")
        self.save_patient.setMinimumSize(QSize(0, 31))
        self.save_patient.setStyleSheet(u"QPushButton{\n"
"	background-color:#34d481;\n"
"	color:#fff;\n"
"	border :none;\n"
"	border-radius:8px;\n"
"	font-weight:bold;\n"
"	font-size:15px;\n"
"}\n"
"QPushButton:pressed {\n"
"                    padding-left: 2px;\n"
"                    padding-top: 2px;\n"
" }")

        self.horizontalLayout_4.addWidget(self.save_patient)

        self.cancel_btn = QPushButton(self.layoutWidget3)
        self.cancel_btn.setObjectName(u"cancel_btn")
        self.cancel_btn.setMinimumSize(QSize(0, 31))
        self.cancel_btn.setStyleSheet(u"QPushButton{\n"
"	background-color:#585858;\n"
"	color:#fff;\n"
"	border :none;\n"
"	border-radius:8px;\n"
"	font-weight:bold;\n"
"	font-size:15px;\n"
"}\n"
"QPushButton:pressed {\n"
"                    padding-left: 2px;\n"
"                    padding-top: 2px;\n"
" }")

        self.horizontalLayout_4.addWidget(self.cancel_btn)


        self.retranslateUi(self)

        QMetaObject.connectSlotsByName(self)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.label.setText(QCoreApplication.translate("Dialog", u"Add New Patient", None))
        self.label_6.setText(QCoreApplication.translate("Dialog", u"Phone Number", None))
        self.phone_lineEdit_5.setText("")
        self.label_8.setText(QCoreApplication.translate("Dialog", u"Age", None))
        self.age_lineEdit_7.setText("")
        self.label_11.setText(QCoreApplication.translate("Dialog", u"Select Pathology", None))
        self.type_patient_comboBox_2.setItemText(0, QCoreApplication.translate("Dialog", u"Alzheimer", None))
        self.type_patient_comboBox_2.setItemText(1, QCoreApplication.translate("Dialog", u"Parkinson", None))

        self.label_7.setText(QCoreApplication.translate("Dialog", u"Select Gender", None))
        self.gender_comboBox.setItemText(0, QCoreApplication.translate("Dialog", u"Male", None))
        self.gender_comboBox.setItemText(1, QCoreApplication.translate("Dialog", u"Female", None))

        self.label_10.setText(QCoreApplication.translate("Dialog", u"Date of Birth", None))
        self.label_9.setText(QCoreApplication.translate("Dialog", u"Last Visit", None))
        self.label_5.setText(QCoreApplication.translate("Dialog", u"Full Name", None))
        self.name_lineEdit_4.setText("")
        self.label_4.setText(QCoreApplication.translate("Dialog", u"Email", None))
        self.email_lineEdit_3.setText("")
        self.save_patient.setText(QCoreApplication.translate("Dialog", u"Add Patient", None))
        self.cancel_btn.setText(QCoreApplication.translate("Dialog", u"Cancel", None))
    # retranslateUi

# Add new pupil when you press a button
        self.save_patient.clicked.connect(self.add_patient_alzheimer)
        self.cancel_btn.clicked.connect(self.close)
    # Apply pointer cursor to all buttons in the layout
        self.apply_cursor_for_buttons()

    # CREATE DATABASE CONNECTION (SQLite)
    def create_connection(self):
        self.mydb = sqlite3.connect("my_mri.db")
        return self.mydb
    
    # Insert New patient alzheimer
    def insert_new_patient_ad(self):
        try:
            # Create connection
            connection = self.create_connection()
            cursor = connection.cursor()

            # Get values from the UI
            gender = self.gender_comboBox.currentText()
            birthday = self.handleDateChange()

            # Assuming birthday is QDate object, we convert it to a string or date format as needed
            birth_date = self.dateofbirth_dateEdit.date()
            age = self.calculate_age(birth_date)

            # Get last visit date as a string
            last_visit_datetime = self.lastvisite_dateTimeEdit.dateTime()
            last_visit_string = last_visit_datetime.toString(Qt.ISODate)  # Format: YYYY-MM-DDTHH:MM:SS

            pathlogy = self.type_patient_comboBox_2.currentText()

            # Gather patient data into a list
            self.new_patient = [
                self.name_lineEdit_4.text(),
                gender,
                birthday,
                age,
                self.phone_lineEdit_5.text(),
                self.email_lineEdit_3.text(),
                last_visit_string,
                pathlogy
            ]

            # SQL query for inserting new patient data
            insert_query = """
                INSERT INTO patient_ad (name, gender, dateofbirth, age, phone, email, lastvisit, pathology)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """
            
            # Execute the query with the parameters
            cursor.execute(insert_query, self.new_patient)
            patient_id = cursor.lastrowid                 # get the auto-ID

            from pathlib import Path
            base_dir    = Path("patient_images")          # top-level folder
            base_dir.mkdir(exist_ok=True)

            patient_dir = base_dir / str(patient_id)      # e.g. patient_images/123
            patient_dir.mkdir(parents=True, exist_ok=True)

            cursor.execute(                               # save relative path
                "UPDATE patient_ad SET imagery = ? WHERE patient_id = ?",
                (str(patient_dir), patient_id)
            )
            connection.commit()  # Commit the transaction

            # Show the newly inserted patient (optional)
            self.show_inserted_patient_alzheimer()


        except Exception as e:
            print(f"Error occurred: {e}")
        finally:
            cursor.close()
            connection.close()

       
        

    def handleDateChange(self) :
        # Convert Qdate to a string in the format 'YYY-MM-DD'
        selected_date = self.dateofbirth_dateEdit.date()
        self.date_string = selected_date.toString(Qt.ISODate)

        return self.date_string
    
    def calculate_age(self, birth_date) :

        #get the current date 
        current_date = datetime.now().date()

        #Create a date object for the birthdate
        birth_datetime = datetime(birth_date.year(), birth_date.month(), birth_date.day()).date()

        # Calculate the difference in years
        age = current_date.year - birth_datetime.year

        # Check  if the brithday has occured this year 
        if (current_date.month, current_date.day) < (birth_datetime.month, birth_datetime.day) : 
            age -=1

        return age    

    def show_inserted_patient_alzheimer(self):

        msg_box = QMessageBox(self)
        msg_box.setWindowTitle("Success")
        msg_box.setText(self.name_lineEdit_4.text() + " inserted into the database" )
        msg_box.exec()

    def add_patient_alzheimer(self) :

        self.insert_new_patient_ad()
        self.accept()

    def apply_cursor_for_buttons(self):
        # This method applies pointer cursor and styles to specific buttons
        self.set_pointer_cursor_for_specific_buttons()

    def set_pointer_cursor_for_specific_buttons(self):
        # Define the list of buttons
        buttons = [
            self.save_patient,
            self.cancel_btn
        ]
        
        # Iterate through each button in the list
        for button in buttons:
            # Set the pointer cursor
            button.setCursor(Qt.PointingHandCursor)

         
