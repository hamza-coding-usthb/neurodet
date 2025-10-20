# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'modifi_doctors.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QFrame, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QVBoxLayout, QWidget)

class Modify_doctor(QDialog):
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
        self.label.setGeometry(QRect(30, 20, 311, 31))
        font = QFont()
        font.setFamilies([u"MS Shell Dlg 2"])
        font.setPointSize(20)
        font.setBold(True)
        self.label.setFont(font)
        self.layoutWidget = QWidget(self)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.layoutWidget.setGeometry(QRect(20, 80, 491, 71))
        self.horizontalLayout_3 = QHBoxLayout(self.layoutWidget)
        self.horizontalLayout_3.setSpacing(15)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.label_5 = QLabel(self.layoutWidget)
        self.label_5.setObjectName(u"label_5")
        font1 = QFont()
        font1.setFamilies([u"Arial"])
        font1.setPointSize(12)
        self.label_5.setFont(font1)

        self.verticalLayout_4.addWidget(self.label_5)

        self.name_lineEdit_doctor_edit = QLineEdit(self.layoutWidget)
        self.name_lineEdit_doctor_edit.setObjectName(u"name_lineEdit_doctor_edit")
        self.name_lineEdit_doctor_edit.setMinimumSize(QSize(0, 31))
        self.name_lineEdit_doctor_edit.setMaximumSize(QSize(16777215, 31))

        self.verticalLayout_4.addWidget(self.name_lineEdit_doctor_edit)


        self.horizontalLayout_3.addLayout(self.verticalLayout_4)

        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.label_4 = QLabel(self.layoutWidget)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setFont(font1)

        self.verticalLayout_3.addWidget(self.label_4)

        self.email_lineEdit_doctor_edit = QLineEdit(self.layoutWidget)
        self.email_lineEdit_doctor_edit.setObjectName(u"email_lineEdit_doctor_edit")
        self.email_lineEdit_doctor_edit.setMinimumSize(QSize(0, 31))
        self.email_lineEdit_doctor_edit.setMaximumSize(QSize(16777215, 31))

        self.verticalLayout_3.addWidget(self.email_lineEdit_doctor_edit)


        self.horizontalLayout_3.addLayout(self.verticalLayout_3)

        self.layoutWidget1 = QWidget(self)
        self.layoutWidget1.setObjectName(u"layoutWidget1")
        self.layoutWidget1.setGeometry(QRect(230, 330, 281, 41))
        self.horizontalLayout_4 = QHBoxLayout(self.layoutWidget1)
        self.horizontalLayout_4.setSpacing(15)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.save_doctor_edit = QPushButton(self.layoutWidget1)
        self.save_doctor_edit.setObjectName(u"save_doctor_edit")
        self.save_doctor_edit.setMinimumSize(QSize(0, 31))
        self.save_doctor_edit.setStyleSheet(u"QPushButton{\n"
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

        self.horizontalLayout_4.addWidget(self.save_doctor_edit)

        self.cancel_btn_doctor_edit = QPushButton(self.layoutWidget1)
        self.cancel_btn_doctor_edit.setObjectName(u"cancel_btn_doctor_edit")
        self.cancel_btn_doctor_edit.setMinimumSize(QSize(0, 31))
        self.cancel_btn_doctor_edit.setStyleSheet(u"QPushButton{\n"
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

        self.horizontalLayout_4.addWidget(self.cancel_btn_doctor_edit)

        self.layoutWidget_2 = QWidget(self)
        self.layoutWidget_2.setObjectName(u"layoutWidget_2")
        self.layoutWidget_2.setGeometry(QRect(20, 160, 491, 71))
        self.horizontalLayout_5 = QHBoxLayout(self.layoutWidget_2)
        self.horizontalLayout_5.setSpacing(15)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.label_6 = QLabel(self.layoutWidget_2)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setFont(font1)

        self.verticalLayout_5.addWidget(self.label_6)

        self.adress_lineEdit_doctor_edit = QLineEdit(self.layoutWidget_2)
        self.adress_lineEdit_doctor_edit.setObjectName(u"adress_lineEdit_doctor_edit")
        self.adress_lineEdit_doctor_edit.setMinimumSize(QSize(0, 31))
        self.adress_lineEdit_doctor_edit.setMaximumSize(QSize(16777215, 31))

        self.verticalLayout_5.addWidget(self.adress_lineEdit_doctor_edit)


        self.horizontalLayout_5.addLayout(self.verticalLayout_5)

        self.verticalLayout_6 = QVBoxLayout()
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.label_7 = QLabel(self.layoutWidget_2)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setFont(font1)

        self.verticalLayout_6.addWidget(self.label_7)

        self.speciality_lineEdit_doctor_edit = QLineEdit(self.layoutWidget_2)
        self.speciality_lineEdit_doctor_edit.setObjectName(u"speciality_lineEdit_doctor_edit")
        self.speciality_lineEdit_doctor_edit.setMinimumSize(QSize(0, 31))
        self.speciality_lineEdit_doctor_edit.setMaximumSize(QSize(16777215, 31))

        self.verticalLayout_6.addWidget(self.speciality_lineEdit_doctor_edit)


        self.horizontalLayout_5.addLayout(self.verticalLayout_6)

        self.layoutWidget_3 = QWidget(self)
        self.layoutWidget_3.setObjectName(u"layoutWidget_3")
        self.layoutWidget_3.setGeometry(QRect(20, 240, 491, 71))
        self.horizontalLayout_6 = QHBoxLayout(self.layoutWidget_3)
        self.horizontalLayout_6.setSpacing(15)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.label_8 = QLabel(self.layoutWidget_3)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setFont(font1)

        self.verticalLayout_7.addWidget(self.label_8)

        self.phone_lineEdit_doctor_edit = QLineEdit(self.layoutWidget_3)
        self.phone_lineEdit_doctor_edit.setObjectName(u"phone_lineEdit_doctor_edit")
        self.phone_lineEdit_doctor_edit.setMinimumSize(QSize(0, 31))
        self.phone_lineEdit_doctor_edit.setMaximumSize(QSize(16777215, 31))

        self.verticalLayout_7.addWidget(self.phone_lineEdit_doctor_edit)


        self.horizontalLayout_6.addLayout(self.verticalLayout_7)

        self.verticalLayout_8 = QVBoxLayout()
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.label_9 = QLabel(self.layoutWidget_3)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setFont(font1)

        self.verticalLayout_8.addWidget(self.label_9)

        self.departement_lineEdit_doctor_edit = QLineEdit(self.layoutWidget_3)
        self.departement_lineEdit_doctor_edit.setObjectName(u"departement_lineEdit_doctor_edit")
        self.departement_lineEdit_doctor_edit.setMinimumSize(QSize(0, 31))
        self.departement_lineEdit_doctor_edit.setMaximumSize(QSize(16777215, 31))

        self.verticalLayout_8.addWidget(self.departement_lineEdit_doctor_edit)


        self.horizontalLayout_6.addLayout(self.verticalLayout_8)


        self.retranslateUi(self)

        QMetaObject.connectSlotsByName(self)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.label.setText(QCoreApplication.translate("Dialog", u"Edit Radiologist", None))
        self.label_5.setText(QCoreApplication.translate("Dialog", u"Full Name", None))
        self.name_lineEdit_doctor_edit.setText("")
        self.label_4.setText(QCoreApplication.translate("Dialog", u"Email", None))
        self.email_lineEdit_doctor_edit.setText("")
        self.save_doctor_edit.setText(QCoreApplication.translate("Dialog", u"Edit Radiologist", None))
        self.cancel_btn_doctor_edit.setText(QCoreApplication.translate("Dialog", u"Cancel", None))
        self.label_6.setText(QCoreApplication.translate("Dialog", u"Adress", None))
        self.adress_lineEdit_doctor_edit.setText("")
        self.label_7.setText(QCoreApplication.translate("Dialog", u"Specialty", None))
        self.speciality_lineEdit_doctor_edit.setText("")
        self.label_8.setText(QCoreApplication.translate("Dialog", u"Phone Number", None))
        self.phone_lineEdit_doctor_edit.setText("")
        self.label_9.setText(QCoreApplication.translate("Dialog", u"Department", None))
        self.departement_lineEdit_doctor_edit.setText("")
    # retranslateUi


