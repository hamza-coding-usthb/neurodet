# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'modifi_patientdialog.ui'
##
## Created by: Qt User Interface Compiler version 6.8.1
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
    QWidget)

class Modifi_alzheimer(QDialog):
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
"    background-color: #000;\n"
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

        self.phone_lineEdit_edit = QLineEdit(self.layoutWidget)
        self.phone_lineEdit_edit.setObjectName(u"phone_lineEdit_edit")
        self.phone_lineEdit_edit.setMinimumSize(QSize(0, 31))
        self.phone_lineEdit_edit.setMaximumSize(QSize(16777215, 31))

        self.verticalLayout_5.addWidget(self.phone_lineEdit_edit)


        self.horizontalLayout.addLayout(self.verticalLayout_5)

        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.label_8 = QLabel(self.layoutWidget)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setFont(font1)

        self.verticalLayout_7.addWidget(self.label_8)

        self.age_lineEdit_edit = QLineEdit(self.layoutWidget)
        self.age_lineEdit_edit.setObjectName(u"age_lineEdit_edit")
        self.age_lineEdit_edit.setMinimumSize(QSize(0, 31))
        self.age_lineEdit_edit.setMaximumSize(QSize(16777215, 31))

        self.verticalLayout_7.addWidget(self.age_lineEdit_edit)


        self.horizontalLayout.addLayout(self.verticalLayout_7)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label_11 = QLabel(self.layoutWidget)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setFont(font1)

        self.verticalLayout_2.addWidget(self.label_11)

        self.edit_pathology = QComboBox(self.layoutWidget)
        self.edit_pathology.addItem("")
        self.edit_pathology.addItem("")
        self.edit_pathology.setObjectName(u"edit_pathology")
        self.edit_pathology.setMinimumSize(QSize(150, 31))
        self.edit_pathology.setMaximumSize(QSize(150, 31))

        self.verticalLayout_2.addWidget(self.edit_pathology)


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

        self.gender_comboBox_edit = QComboBox(self.layoutWidget1)
        self.gender_comboBox_edit.addItem("")
        self.gender_comboBox_edit.addItem("")
        self.gender_comboBox_edit.setObjectName(u"gender_comboBox_edit")
        self.gender_comboBox_edit.setMinimumSize(QSize(0, 31))
        self.gender_comboBox_edit.setMaximumSize(QSize(16777215, 31))

        self.verticalLayout.addWidget(self.gender_comboBox_edit)


        self.horizontalLayout_2.addLayout(self.verticalLayout)

        self.verticalLayout_8 = QVBoxLayout()
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.label_10 = QLabel(self.layoutWidget1)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setFont(font1)

        self.verticalLayout_8.addWidget(self.label_10)

        self.dateofbirth_dateEdit_edit = QDateEdit(self.layoutWidget1)
        self.dateofbirth_dateEdit_edit.setObjectName(u"dateofbirth_dateEdit_edit")
        self.dateofbirth_dateEdit_edit.setMinimumSize(QSize(0, 31))
        self.dateofbirth_dateEdit_edit.setMaximumSize(QSize(16777215, 31))
        self.dateofbirth_dateEdit_edit.setStyleSheet(u"border : 1px solid white;")

        self.verticalLayout_8.addWidget(self.dateofbirth_dateEdit_edit)


        self.horizontalLayout_2.addLayout(self.verticalLayout_8)

        self.verticalLayout_6 = QVBoxLayout()
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.label_9 = QLabel(self.layoutWidget1)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setFont(font1)

        self.verticalLayout_6.addWidget(self.label_9)

        self.lastvisite_dateTimeEdit_edit = QDateTimeEdit(self.layoutWidget1)
        self.lastvisite_dateTimeEdit_edit.setObjectName(u"lastvisite_dateTimeEdit_edit")
        self.lastvisite_dateTimeEdit_edit.setMinimumSize(QSize(0, 31))
        self.lastvisite_dateTimeEdit_edit.setMaximumSize(QSize(16777215, 31))

        self.verticalLayout_6.addWidget(self.lastvisite_dateTimeEdit_edit)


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

        self.name_lineEdit_edit = QLineEdit(self.layoutWidget2)
        self.name_lineEdit_edit.setObjectName(u"name_lineEdit_edit")
        self.name_lineEdit_edit.setMinimumSize(QSize(0, 31))
        self.name_lineEdit_edit.setMaximumSize(QSize(16777215, 31))

        self.verticalLayout_4.addWidget(self.name_lineEdit_edit)


        self.horizontalLayout_3.addLayout(self.verticalLayout_4)

        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.label_4 = QLabel(self.layoutWidget2)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setFont(font1)

        self.verticalLayout_3.addWidget(self.label_4)

        self.email_lineEdit_edit = QLineEdit(self.layoutWidget2)
        self.email_lineEdit_edit.setObjectName(u"email_lineEdit_edit")
        self.email_lineEdit_edit.setMinimumSize(QSize(0, 31))
        self.email_lineEdit_edit.setMaximumSize(QSize(16777215, 31))

        self.verticalLayout_3.addWidget(self.email_lineEdit_edit)


        self.horizontalLayout_3.addLayout(self.verticalLayout_3)

        self.layoutWidget3 = QWidget(self)
        self.layoutWidget3.setObjectName(u"layoutWidget3")
        self.layoutWidget3.setGeometry(QRect(230, 330, 281, 41))
        self.horizontalLayout_4 = QHBoxLayout(self.layoutWidget3)
        self.horizontalLayout_4.setSpacing(15)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.edit_patient = QPushButton(self.layoutWidget3)
        self.edit_patient.setObjectName(u"edit_patient")
        self.edit_patient.setMinimumSize(QSize(0, 31))
        self.edit_patient.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.edit_patient.setStyleSheet(u"QPushButton{\n"
"	background-color:#f9a825;\n"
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

        self.horizontalLayout_4.addWidget(self.edit_patient)

        self.cancel_btn_edit = QPushButton(self.layoutWidget3)
        self.cancel_btn_edit.setObjectName(u"cancel_btn_edit")
        self.cancel_btn_edit.setMinimumSize(QSize(0, 31))
        self.cancel_btn_edit.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.cancel_btn_edit.setStyleSheet(u"QPushButton{\n"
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

        self.horizontalLayout_4.addWidget(self.cancel_btn_edit)


        self.retranslateUi(self)

        QMetaObject.connectSlotsByName(self)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.label.setText(QCoreApplication.translate("Dialog", u"Edit Patient", None))
        self.label_6.setText(QCoreApplication.translate("Dialog", u"Phone Number", None))
        self.phone_lineEdit_edit.setText("")
        self.label_8.setText(QCoreApplication.translate("Dialog", u"Age", None))
        self.age_lineEdit_edit.setText("")
        self.label_11.setText(QCoreApplication.translate("Dialog", u"Select Pathology", None))
        self.edit_pathology.setItemText(0, QCoreApplication.translate("Dialog", u"Alzheimer", None))
        self.edit_pathology.setItemText(1, QCoreApplication.translate("Dialog", u"Parkinson", None))

        self.label_7.setText(QCoreApplication.translate("Dialog", u"Select Gender", None))
        self.gender_comboBox_edit.setItemText(0, QCoreApplication.translate("Dialog", u"Male", None))
        self.gender_comboBox_edit.setItemText(1, QCoreApplication.translate("Dialog", u"Female", None))

        self.label_10.setText(QCoreApplication.translate("Dialog", u"Date of Birth", None))
        self.label_9.setText(QCoreApplication.translate("Dialog", u"Last Visit", None))
        self.label_5.setText(QCoreApplication.translate("Dialog", u"Full Name", None))
        self.name_lineEdit_edit.setText("")
        self.label_4.setText(QCoreApplication.translate("Dialog", u"Email", None))
        self.email_lineEdit_edit.setText("")
        self.edit_patient.setText(QCoreApplication.translate("Dialog", u"Edit Patient", None))
        self.cancel_btn_edit.setText(QCoreApplication.translate("Dialog", u"Cancel", None))
    # retranslateUi


