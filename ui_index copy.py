# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'index.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QGridLayout,
    QHBoxLayout, QHeaderView, QLabel, QLineEdit,
    QMainWindow, QPushButton, QSizePolicy, QSpacerItem,
    QStackedWidget, QTableWidget, QTableWidgetItem, QVBoxLayout,
    QWidget)
import resources_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1231, 867)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.layoutWidget = QWidget(self.centralwidget)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.layoutWidget.setGeometry(QRect(-7, -8, 1241, 881))
        self.gridLayout = QGridLayout(self.layoutWidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.icon_only_widget = QWidget(self.layoutWidget)
        self.icon_only_widget.setObjectName(u"icon_only_widget")
        self.icon_only_widget.setMinimumSize(QSize(71, 0))
        self.icon_only_widget.setMaximumSize(QSize(71, 16777215))
        self.icon_only_widget.setStyleSheet(u"QWidget{\n"
"background-color: rgb(0, 0, 0);\n"
"\n"
"}\n"
"QPushButton:checked{\n"
"background-color:white;\n"
"border-radius:3px;\n"
"}")
        self.verticalLayout_12 = QVBoxLayout(self.icon_only_widget)
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.verticalLayout_12.setContentsMargins(-1, 30, -1, -1)
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalSpacer = QSpacerItem(17, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer)

        self.label_4 = QLabel(self.icon_only_widget)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setMaximumSize(QSize(40, 40))
        self.label_4.setPixmap(QPixmap(u":/icons/logo.png"))
        self.label_4.setScaledContents(True)

        self.horizontalLayout_2.addWidget(self.label_4)

        self.horizontalSpacer_2 = QSpacerItem(18, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_2)


        self.verticalLayout_12.addLayout(self.horizontalLayout_2)

        self.verticalLayout_9 = QVBoxLayout()
        self.verticalLayout_9.setSpacing(30)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.verticalLayout_9.setContentsMargins(-1, 35, -1, -1)
        self.dashboard_1 = QPushButton(self.icon_only_widget)
        self.dashboard_1.setObjectName(u"dashboard_1")
        self.dashboard_1.setStyleSheet(u"border:none;")
        icon = QIcon()
        icon.addFile(u":/icons/dashboardsmall1.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        icon.addFile(u":/icons/dashboardsmall2.png", QSize(), QIcon.Mode.Normal, QIcon.State.On)
        self.dashboard_1.setIcon(icon)
        self.dashboard_1.setCheckable(True)
        self.dashboard_1.setAutoExclusive(True)

        self.verticalLayout_9.addWidget(self.dashboard_1)

        self.institution_1 = QPushButton(self.icon_only_widget)
        self.institution_1.setObjectName(u"institution_1")
        self.institution_1.setStyleSheet(u"border:none;")
        icon1 = QIcon()
        icon1.addFile(u":/icons/institutionsmall1.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        icon1.addFile(u":/icons/institutionsmall2.png", QSize(), QIcon.Mode.Normal, QIcon.State.On)
        self.institution_1.setIcon(icon1)
        self.institution_1.setIconSize(QSize(100, 18))
        self.institution_1.setCheckable(True)
        self.institution_1.setAutoExclusive(True)

        self.verticalLayout_9.addWidget(self.institution_1)

        self.students_1 = QPushButton(self.icon_only_widget)
        self.students_1.setObjectName(u"students_1")
        self.students_1.setStyleSheet(u"border:none;")
        icon2 = QIcon()
        icon2.addFile(u":/icons/studentssmall1.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        icon2.addFile(u":/icons/studentssmall2.png", QSize(), QIcon.Mode.Normal, QIcon.State.On)
        self.students_1.setIcon(icon2)
        self.students_1.setIconSize(QSize(100, 20))
        self.students_1.setCheckable(True)
        self.students_1.setAutoExclusive(True)

        self.verticalLayout_9.addWidget(self.students_1)

        self.teachers_1 = QPushButton(self.icon_only_widget)
        self.teachers_1.setObjectName(u"teachers_1")
        self.teachers_1.setStyleSheet(u"border:none;")
        icon3 = QIcon()
        icon3.addFile(u":/icons/teacherssmall1.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        icon3.addFile(u":/icons/teacherssmall2.png", QSize(), QIcon.Mode.Normal, QIcon.State.On)
        self.teachers_1.setIcon(icon3)
        self.teachers_1.setIconSize(QSize(100, 20))
        self.teachers_1.setCheckable(True)
        self.teachers_1.setAutoExclusive(True)

        self.verticalLayout_9.addWidget(self.teachers_1)


        self.verticalLayout_12.addLayout(self.verticalLayout_9)

        self.verticalSpacer_2 = QSpacerItem(20, 452, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_12.addItem(self.verticalSpacer_2)

        self.verticalLayout_10 = QVBoxLayout()
        self.verticalLayout_10.setSpacing(30)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.verticalLayout_10.setContentsMargins(-1, -1, -1, 150)
        self.settings_1 = QPushButton(self.icon_only_widget)
        self.settings_1.setObjectName(u"settings_1")
        self.settings_1.setStyleSheet(u"border:none;")
        icon4 = QIcon()
        icon4.addFile(u":/icons/settingssmall1.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        icon4.addFile(u":/icons/settingssmall2.png", QSize(), QIcon.Mode.Normal, QIcon.State.On)
        self.settings_1.setIcon(icon4)
        self.settings_1.setIconSize(QSize(100, 20))
        self.settings_1.setCheckable(True)
        self.settings_1.setAutoExclusive(True)

        self.verticalLayout_10.addWidget(self.settings_1)

        self.signout_1 = QPushButton(self.icon_only_widget)
        self.signout_1.setObjectName(u"signout_1")
        self.signout_1.setStyleSheet(u"border:none;")
        icon5 = QIcon()
        icon5.addFile(u":/icons/signoutsmall1.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        icon5.addFile(u":/icons/signoutsmall2.png", QSize(), QIcon.Mode.Normal, QIcon.State.On)
        self.signout_1.setIcon(icon5)
        self.signout_1.setIconSize(QSize(100, 17))
        self.signout_1.setCheckable(True)
        self.signout_1.setAutoExclusive(True)

        self.verticalLayout_10.addWidget(self.signout_1)


        self.verticalLayout_12.addLayout(self.verticalLayout_10)


        self.gridLayout.addWidget(self.icon_only_widget, 0, 0, 1, 1)

        self.icon_text_widget = QWidget(self.layoutWidget)
        self.icon_text_widget.setObjectName(u"icon_text_widget")
        self.icon_text_widget.setStyleSheet(u"QWidget{\n"
"background-color: rgb(0, 0, 0);\n"
"color:#ffffff;\n"
"}\n"
"QPushButton{\n"
"height:30px;\n"
"border:none;\n"
"}")
        self.verticalLayout_11 = QVBoxLayout(self.icon_text_widget)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.verticalLayout_11.setContentsMargins(-1, 30, -1, -1)
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setSpacing(20)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(20, -1, -1, -1)
        self.label_2 = QLabel(self.icon_text_widget)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setMaximumSize(QSize(40, 40))
        self.label_2.setPixmap(QPixmap(u":/icons/logo.png"))
        self.label_2.setScaledContents(True)

        self.horizontalLayout.addWidget(self.label_2)

        self.label_3 = QLabel(self.icon_text_widget)
        self.label_3.setObjectName(u"label_3")
        font = QFont()
        font.setPointSize(20)
        font.setBold(True)
        self.label_3.setFont(font)

        self.horizontalLayout.addWidget(self.label_3)


        self.verticalLayout_11.addLayout(self.horizontalLayout)

        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setSpacing(15)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(-1, 35, -1, -1)
        self.dashboard_2 = QPushButton(self.icon_text_widget)
        self.dashboard_2.setObjectName(u"dashboard_2")
        self.dashboard_2.setStyleSheet(u"QPushButton{\n"
"padding-left:-60px;\n"
"}\n"
"QPushButton:checked{\n"
"background-color:white;\n"
"border-radius:3px;\n"
"}")
        icon6 = QIcon()
        icon6.addFile(u":/icons/dashboard2.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        icon6.addFile(u":/icons/dashboard1.png", QSize(), QIcon.Mode.Normal, QIcon.State.On)
        self.dashboard_2.setIcon(icon6)
        self.dashboard_2.setIconSize(QSize(100, 60))
        self.dashboard_2.setCheckable(True)
        self.dashboard_2.setAutoExclusive(True)

        self.verticalLayout_7.addWidget(self.dashboard_2)

        self.institution_2 = QPushButton(self.icon_text_widget)
        self.institution_2.setObjectName(u"institution_2")
        self.institution_2.setStyleSheet(u"QPushButton{\n"
"padding-left:-67px;\n"
"}\n"
"QPushButton:checked{\n"
"background-color:white;\n"
"border-radius:3px;\n"
"}")
        icon7 = QIcon()
        icon7.addFile(u":/icons/doctors2.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        icon7.addFile(u":/icons/doctors1.png", QSize(), QIcon.Mode.Normal, QIcon.State.On)
        self.institution_2.setIcon(icon7)
        self.institution_2.setIconSize(QSize(100, 60))
        self.institution_2.setCheckable(True)
        self.institution_2.setAutoExclusive(True)

        self.verticalLayout_7.addWidget(self.institution_2)

        self.students = QFrame(self.icon_text_widget)
        self.students.setObjectName(u"students")
        self.students.setFrameShape(QFrame.StyledPanel)
        self.students.setFrameShadow(QFrame.Raised)
        self.verticalLayout_4 = QVBoxLayout(self.students)
        self.verticalLayout_4.setSpacing(0)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.students_2 = QPushButton(self.students)
        self.students_2.setObjectName(u"students_2")
        icon8 = QIcon()
        icon8.addFile(u":/icons/students3.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        icon8.addFile(u":/icons/students4.png", QSize(), QIcon.Mode.Normal, QIcon.State.On)
        self.students_2.setIcon(icon8)
        self.students_2.setIconSize(QSize(200, 60))
        self.students_2.setCheckable(True)
        self.students_2.setAutoExclusive(True)

        self.verticalLayout_4.addWidget(self.students_2)

        self.students_dropdown = QFrame(self.students)
        self.students_dropdown.setObjectName(u"students_dropdown")
        self.students_dropdown.setStyleSheet(u"border:none;")
        self.students_dropdown.setFrameShape(QFrame.StyledPanel)
        self.students_dropdown.setFrameShadow(QFrame.Raised)
        self.verticalLayout = QVBoxLayout(self.students_dropdown)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.student_info = QPushButton(self.students_dropdown)
        self.student_info.setObjectName(u"student_info")
        self.student_info.setStyleSheet(u"QPushButton{\n"
"padding-left:33px;\n"
"}\n"
"QPushButton:hover{\n"
"color:#12b298;\n"
"}\n"
"")
        self.student_info.setCheckable(True)

        self.verticalLayout.addWidget(self.student_info)

        self.student_pay = QPushButton(self.students_dropdown)
        self.student_pay.setObjectName(u"student_pay")
        self.student_pay.setStyleSheet(u"QPushButton{\n"
"padding-left:4px;\n"
"}\n"
"QPushButton:hover{\n"
"color:#12b298;\n"
"}\n"
"")
        self.student_pay.setCheckable(True)
        self.student_pay.setAutoExclusive(False)

        self.verticalLayout.addWidget(self.student_pay)

        self.student_trans = QPushButton(self.students_dropdown)
        self.student_trans.setObjectName(u"student_trans")
        self.student_trans.setStyleSheet(u"QPushButton{\n"
"padding-left:-26px;\n"
"}\n"
"QPushButton:hover{\n"
"color:#12b298;\n"
"}\n"
"")
        self.student_trans.setCheckable(True)
        self.student_trans.setAutoExclusive(False)

        self.verticalLayout.addWidget(self.student_trans)


        self.verticalLayout_4.addWidget(self.students_dropdown)


        self.verticalLayout_7.addWidget(self.students)

        self.teachers = QFrame(self.icon_text_widget)
        self.teachers.setObjectName(u"teachers")
        self.teachers.setFrameShape(QFrame.StyledPanel)
        self.teachers.setFrameShadow(QFrame.Raised)
        self.verticalLayout_5 = QVBoxLayout(self.teachers)
        self.verticalLayout_5.setSpacing(0)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.teachers_2 = QPushButton(self.teachers)
        self.teachers_2.setObjectName(u"teachers_2")
        self.teachers_2.setStyleSheet(u"")
        icon9 = QIcon()
        icon9.addFile(u":/icons/teachers3.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        icon9.addFile(u":/icons/teachers4.png", QSize(), QIcon.Mode.Normal, QIcon.State.On)
        self.teachers_2.setIcon(icon9)
        self.teachers_2.setIconSize(QSize(200, 60))
        self.teachers_2.setCheckable(True)
        self.teachers_2.setAutoExclusive(True)

        self.verticalLayout_5.addWidget(self.teachers_2)

        self.teachers_dropdown = QFrame(self.teachers)
        self.teachers_dropdown.setObjectName(u"teachers_dropdown")
        self.teachers_dropdown.setStyleSheet(u"border:none;")
        self.teachers_dropdown.setFrameShape(QFrame.StyledPanel)
        self.teachers_dropdown.setFrameShadow(QFrame.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.teachers_dropdown)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.teacher_info = QPushButton(self.teachers_dropdown)
        self.teacher_info.setObjectName(u"teacher_info")
        self.teacher_info.setStyleSheet(u"QPushButton{\n"
"padding-left:35px;\n"
"}\n"
"QPushButton:hover{\n"
"color:#12b298;\n"
"}\n"
"")
        self.teacher_info.setCheckable(True)
        self.teacher_info.setAutoExclusive(False)

        self.verticalLayout_2.addWidget(self.teacher_info)

        self.teacher_pay = QPushButton(self.teachers_dropdown)
        self.teacher_pay.setObjectName(u"teacher_pay")
        self.teacher_pay.setStyleSheet(u"QPushButton{\n"
"padding-left:6px;\n"
"}\n"
"QPushButton:hover{\n"
"color:#12b298;\n"
"}\n"
"")
        self.teacher_pay.setCheckable(True)
        self.teacher_pay.setAutoExclusive(False)

        self.verticalLayout_2.addWidget(self.teacher_pay)

        self.teacher_trans = QPushButton(self.teachers_dropdown)
        self.teacher_trans.setObjectName(u"teacher_trans")
        self.teacher_trans.setStyleSheet(u"QPushButton{\n"
"padding-left:-23px;\n"
"}\n"
"QPushButton:hover{\n"
"color:#12b298;\n"
"}\n"
"")
        self.teacher_trans.setCheckable(True)
        self.teacher_trans.setAutoExclusive(False)

        self.verticalLayout_2.addWidget(self.teacher_trans)


        self.verticalLayout_5.addWidget(self.teachers_dropdown)


        self.verticalLayout_7.addWidget(self.teachers)


        self.verticalLayout_11.addLayout(self.verticalLayout_7)

        self.verticalSpacer = QSpacerItem(38, 86, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_11.addItem(self.verticalSpacer)

        self.verticalLayout_8 = QVBoxLayout()
        self.verticalLayout_8.setSpacing(15)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(-1, -1, -1, 145)
        self.settings_2 = QPushButton(self.icon_text_widget)
        self.settings_2.setObjectName(u"settings_2")
        self.settings_2.setStyleSheet(u"QPushButton{\n"
"padding-left:-67px;\n"
"}\n"
"QPushButton:checked{\n"
"background-color:white;\n"
"border-radius:3px;\n"
"}")
        icon10 = QIcon()
        icon10.addFile(u":/icons/settings2.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        icon10.addFile(u":/icons/settings1.png", QSize(), QIcon.Mode.Normal, QIcon.State.On)
        self.settings_2.setIcon(icon10)
        self.settings_2.setIconSize(QSize(150, 60))
        self.settings_2.setCheckable(True)
        self.settings_2.setAutoExclusive(True)

        self.verticalLayout_8.addWidget(self.settings_2)

        self.signout_2 = QPushButton(self.icon_text_widget)
        self.signout_2.setObjectName(u"signout_2")
        self.signout_2.setStyleSheet(u"QPushButton{\n"
"padding-left:-60px;\n"
"}\n"
"QPushButton:checked{\n"
"background-color:white;\n"
"border-radius:3px;\n"
"}")
        icon11 = QIcon()
        icon11.addFile(u":/icons/signout2.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        icon11.addFile(u":/icons/signout1.png", QSize(), QIcon.Mode.Normal, QIcon.State.On)
        self.signout_2.setIcon(icon11)
        self.signout_2.setIconSize(QSize(100, 60))
        self.signout_2.setCheckable(True)
        self.signout_2.setAutoExclusive(True)

        self.verticalLayout_8.addWidget(self.signout_2)


        self.verticalLayout_11.addLayout(self.verticalLayout_8)


        self.gridLayout.addWidget(self.icon_text_widget, 0, 1, 1, 1)

        self.verticalLayout_14 = QVBoxLayout()
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.header_widget = QWidget(self.layoutWidget)
        self.header_widget.setObjectName(u"header_widget")
        self.horizontalLayout_5 = QHBoxLayout(self.header_widget)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setSpacing(25)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.pushButton = QPushButton(self.header_widget)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setStyleSheet(u"border:none;")
        icon12 = QIcon()
        icon12.addFile(u":/icons/menu.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton.setIcon(icon12)
        self.pushButton.setIconSize(QSize(29, 35))
        self.pushButton.setCheckable(True)

        self.horizontalLayout_4.addWidget(self.pushButton)

        self.verticalLayout_13 = QVBoxLayout()
        self.verticalLayout_13.setSpacing(0)
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.verticalLayout_13.setContentsMargins(-1, 25, -1, 25)
        self.label = QLabel(self.header_widget)
        self.label.setObjectName(u"label")
        font1 = QFont()
        font1.setPointSize(15)
        font1.setBold(True)
        self.label.setFont(font1)

        self.verticalLayout_13.addWidget(self.label)

        self.label_5 = QLabel(self.header_widget)
        self.label_5.setObjectName(u"label_5")
        font2 = QFont()
        font2.setPointSize(10)
        self.label_5.setFont(font2)
        self.label_5.setStyleSheet(u"color: rgb(72, 72, 72);")

        self.verticalLayout_13.addWidget(self.label_5)


        self.horizontalLayout_4.addLayout(self.verticalLayout_13)


        self.horizontalLayout_5.addLayout(self.horizontalLayout_4)

        self.horizontalSpacer_3 = QSpacerItem(315, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_5.addItem(self.horizontalSpacer_3)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setSpacing(20)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(-1, -1, 25, -1)
        self.lineEdit = QLineEdit(self.header_widget)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setMinimumSize(QSize(0, 31))
        self.lineEdit.setMaximumSize(QSize(16777215, 31))
        self.lineEdit.setStyleSheet(u"QLineEdit{\n"
"padding-left:20px;\n"
"border:1px solid gray;\n"
"border-radius:10px;\n"
"}")

        self.horizontalLayout_3.addWidget(self.lineEdit)

        self.label_6 = QLabel(self.header_widget)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setMaximumSize(QSize(40, 40))
        self.label_6.setPixmap(QPixmap(u":/icons/profile.png"))
        self.label_6.setScaledContents(True)

        self.horizontalLayout_3.addWidget(self.label_6)


        self.horizontalLayout_5.addLayout(self.horizontalLayout_3)


        self.verticalLayout_14.addWidget(self.header_widget)

        self.main_screen_widget = QWidget(self.layoutWidget)
        self.main_screen_widget.setObjectName(u"main_screen_widget")
        self.main_screen_widget.setMinimumSize(QSize(841, 741))
        self.main_screen_widget.setMaximumSize(QSize(920, 741))
        self.main_screen_widget.setStyleSheet(u"")
        self.stackedWidget = QStackedWidget(self.main_screen_widget)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.stackedWidget.setGeometry(QRect(9, 10, 901, 721))
        self.page_dashboard = QWidget()
        self.page_dashboard.setObjectName(u"page_dashboard")
        self.label_7 = QLabel(self.page_dashboard)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setGeometry(QRect(326, 172, 301, 171))
        font3 = QFont()
        font3.setPointSize(25)
        font3.setBold(False)
        self.label_7.setFont(font3)
        self.stackedWidget.addWidget(self.page_dashboard)
        self.page_studentsinfo = QWidget()
        self.page_studentsinfo.setObjectName(u"page_studentsinfo")
        self.label_8 = QLabel(self.page_studentsinfo)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setGeometry(QRect(10, -20, 331, 71))
        self.label_8.setFont(font)
        self.label_19 = QLabel(self.page_studentsinfo)
        self.label_19.setObjectName(u"label_19")
        self.label_19.setGeometry(QRect(10, 10, 301, 71))
        font4 = QFont()
        font4.setPointSize(10)
        font4.setBold(False)
        self.label_19.setFont(font4)
        self.patient_info_table = QTableWidget(self.page_studentsinfo)
        if (self.patient_info_table.columnCount() < 9):
            self.patient_info_table.setColumnCount(9)
        __qtablewidgetitem = QTableWidgetItem()
        self.patient_info_table.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.patient_info_table.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.patient_info_table.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.patient_info_table.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.patient_info_table.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.patient_info_table.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.patient_info_table.setHorizontalHeaderItem(6, __qtablewidgetitem6)
        __qtablewidgetitem7 = QTableWidgetItem()
        self.patient_info_table.setHorizontalHeaderItem(7, __qtablewidgetitem7)
        __qtablewidgetitem8 = QTableWidgetItem()
        self.patient_info_table.setHorizontalHeaderItem(8, __qtablewidgetitem8)
        self.patient_info_table.setObjectName(u"patient_info_table")
        self.patient_info_table.setGeometry(QRect(10, 170, 901, 421))
        self.patient_info_table.setMinimumSize(QSize(901, 421))
        self.patient_info_table.setStyleSheet(u"QHeaderView::section{\n"
"	font-weight:bold;\n"
"	background-color:#000;\n"
"	color:#fff;\n"
"}\n"
"QtableWidget{\n"
"	alternate-background-color:#B0EDFB;\n"
"	background-color:#f4f9fa;\n"
"}")
        self.patient_info_table.setAlternatingRowColors(True)
        self.widget = QWidget(self.page_studentsinfo)
        self.widget.setObjectName(u"widget")
        self.widget.setGeometry(QRect(10, 60, 461, 41))
        self.horizontalLayout_6 = QHBoxLayout(self.widget)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.save_patient_table = QPushButton(self.widget)
        self.save_patient_table.setObjectName(u"save_patient_table")
        self.save_patient_table.setMinimumSize(QSize(0, 31))
        self.save_patient_table.setStyleSheet(u"QPushButton{\n"
"	background-color:#000;\n"
"	color:#fff;\n"
"	border :none;\n"
"	border-radius:8px;\n"
"	font-weight:bold;\n"
"	font-size:13px;\n"
"}")
        icon13 = QIcon()
        icon13.addFile(u":/icons/add student.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.save_patient_table.setIcon(icon13)

        self.horizontalLayout_6.addWidget(self.save_patient_table)

        self.export_excel = QPushButton(self.widget)
        self.export_excel.setObjectName(u"export_excel")
        self.export_excel.setMinimumSize(QSize(0, 31))
        self.export_excel.setStyleSheet(u"QPushButton{\n"
"	background-color:#34d481;\n"
"	color:#fff;\n"
"	border :none;\n"
"	border-radius:8px;\n"
"	font-weight:bold;\n"
"	font-size:13px;\n"
"}")
        icon14 = QIcon()
        icon14.addFile(u":/icons/excel.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.export_excel.setIcon(icon14)

        self.horizontalLayout_6.addWidget(self.export_excel)

        self.export_pdf = QPushButton(self.widget)
        self.export_pdf.setObjectName(u"export_pdf")
        self.export_pdf.setMinimumSize(QSize(0, 31))
        self.export_pdf.setStyleSheet(u"QPushButton{\n"
"	background-color:#ff4e4e;\n"
"	color:#fff;\n"
"	border :none;\n"
"	border-radius:8px;\n"
"	font-weight:bold;\n"
"	font-size:13px;\n"
"}")
        icon15 = QIcon()
        icon15.addFile(u":/icons/pdf.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.export_pdf.setIcon(icon15)

        self.horizontalLayout_6.addWidget(self.export_pdf)

        self.widget1 = QWidget(self.page_studentsinfo)
        self.widget1.setObjectName(u"widget1")
        self.widget1.setGeometry(QRect(10, 110, 531, 51))
        self.horizontalLayout_7 = QHBoxLayout(self.widget1)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.gender_comboBox_table = QComboBox(self.widget1)
        self.gender_comboBox_table.addItem("")
        self.gender_comboBox_table.addItem("")
        self.gender_comboBox_table.addItem("")
        self.gender_comboBox_table.setObjectName(u"gender_comboBox_table")
        self.gender_comboBox_table.setMinimumSize(QSize(146, 31))
        self.gender_comboBox_table.setMaximumSize(QSize(16777215, 31))
        self.gender_comboBox_table.setStyleSheet(u"QComboBox {\n"
"    border: 2px solid white;\n"
"    border-top-left-radius: 8px;  /* Radius for top-left corner */\n"
"    border-bottom-left-radius: 8px;  /* Radius for bottom-left corner */\n"
"    background-color: #000;\n"
"    color: #fff;\n"
"    padding-left: 15px;\n"
"    font-weight: bold;\n"
"    selection-background-color: #2980B9;\n"
"}")

        self.horizontalLayout_7.addWidget(self.gender_comboBox_table)

        self.search__table = QLineEdit(self.widget1)
        self.search__table.setObjectName(u"search__table")
        self.search__table.setMinimumSize(QSize(0, 31))
        self.search__table.setMaximumSize(QSize(16777215, 31))
        self.search__table.setStyleSheet(u"QLineEdit{\n"
"padding-left:20px;\n"
"border:1px solid gray;\n"
"border-radius:10px;\n"
"}")

        self.horizontalLayout_7.addWidget(self.search__table)

        self.stackedWidget.addWidget(self.page_studentsinfo)
        self.page_studentpay = QWidget()
        self.page_studentpay.setObjectName(u"page_studentpay")
        self.label_12 = QLabel(self.page_studentpay)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setGeometry(QRect(300, 250, 301, 171))
        self.label_12.setFont(font3)
        self.stackedWidget.addWidget(self.page_studentpay)
        self.student_trans_2 = QWidget()
        self.student_trans_2.setObjectName(u"student_trans_2")
        self.label_13 = QLabel(self.student_trans_2)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setGeometry(QRect(310, 250, 361, 171))
        self.label_13.setFont(font3)
        self.stackedWidget.addWidget(self.student_trans_2)
        self.page_techerinfo = QWidget()
        self.page_techerinfo.setObjectName(u"page_techerinfo")
        self.label_9 = QLabel(self.page_techerinfo)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setGeometry(QRect(450, 280, 301, 171))
        self.label_9.setFont(font3)
        self.stackedWidget.addWidget(self.page_techerinfo)
        self.page_teacherpay = QWidget()
        self.page_teacherpay.setObjectName(u"page_teacherpay")
        self.label_14 = QLabel(self.page_teacherpay)
        self.label_14.setObjectName(u"label_14")
        self.label_14.setGeometry(QRect(310, 260, 301, 171))
        self.label_14.setFont(font3)
        self.stackedWidget.addWidget(self.page_teacherpay)
        self.oage_teachertrans = QWidget()
        self.oage_teachertrans.setObjectName(u"oage_teachertrans")
        self.label_15 = QLabel(self.oage_teachertrans)
        self.label_15.setObjectName(u"label_15")
        self.label_15.setGeometry(QRect(250, 390, 301, 171))
        self.label_15.setFont(font3)
        self.stackedWidget.addWidget(self.oage_teachertrans)
        self.page_budget = QWidget()
        self.page_budget.setObjectName(u"page_budget")
        self.label_16 = QLabel(self.page_budget)
        self.label_16.setObjectName(u"label_16")
        self.label_16.setGeometry(QRect(360, 240, 301, 171))
        self.label_16.setFont(font3)
        self.stackedWidget.addWidget(self.page_budget)
        self.page_expaneses = QWidget()
        self.page_expaneses.setObjectName(u"page_expaneses")
        self.label_17 = QLabel(self.page_expaneses)
        self.label_17.setObjectName(u"label_17")
        self.label_17.setGeometry(QRect(410, 240, 301, 171))
        self.label_17.setFont(font3)
        self.stackedWidget.addWidget(self.page_expaneses)
        self.page_overview = QWidget()
        self.page_overview.setObjectName(u"page_overview")
        self.label_18 = QLabel(self.page_overview)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setGeometry(QRect(330, 230, 301, 171))
        self.label_18.setFont(font3)
        self.stackedWidget.addWidget(self.page_overview)
        self.page_settings = QWidget()
        self.page_settings.setObjectName(u"page_settings")
        self.label_10 = QLabel(self.page_settings)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setGeometry(QRect(460, 350, 301, 171))
        self.label_10.setFont(font3)
        self.stackedWidget.addWidget(self.page_settings)
        self.page_insitution = QWidget()
        self.page_insitution.setObjectName(u"page_insitution")
        self.label_11 = QLabel(self.page_insitution)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setGeometry(QRect(430, 300, 301, 171))
        self.label_11.setFont(font3)
        self.stackedWidget.addWidget(self.page_insitution)

        self.verticalLayout_14.addWidget(self.main_screen_widget)


        self.gridLayout.addLayout(self.verticalLayout_14, 0, 2, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        self.students_2.toggled.connect(self.students_dropdown.setHidden)
        self.teachers_2.toggled.connect(self.teachers_dropdown.setHidden)
        self.dashboard_2.toggled.connect(self.dashboard_1.setChecked)
        self.institution_2.toggled.connect(self.institution_1.setChecked)
        self.students_2.toggled.connect(self.students_1.setChecked)
        self.teachers_2.toggled.connect(self.teachers_1.setChecked)
        self.settings_2.toggled.connect(self.settings_1.setChecked)
        self.signout_2.toggled.connect(self.signout_1.setChecked)
        self.signout_1.toggled.connect(MainWindow.close)
        self.signout_2.toggled.connect(MainWindow.close)
        self.pushButton.toggled.connect(self.icon_text_widget.setHidden)
        self.pushButton.toggled.connect(self.icon_only_widget.setVisible)

        self.stackedWidget.setCurrentIndex(1)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label_4.setText("")
        self.dashboard_1.setText("")
        self.institution_1.setText("")
        self.students_1.setText("")
        self.teachers_1.setText("")
        self.settings_1.setText("")
        self.signout_1.setText("")
        self.label_2.setText("")
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"NEURODET", None))
        self.dashboard_2.setText("")
        self.institution_2.setText("")
        self.students_2.setText("")
        self.student_info.setText(QCoreApplication.translate("MainWindow", u"Patients Informations", None))
        self.student_pay.setText(QCoreApplication.translate("MainWindow", u"Patients History", None))
        self.student_trans.setText(QCoreApplication.translate("MainWindow", u"Prediction", None))
        self.teachers_2.setText("")
        self.teacher_info.setText(QCoreApplication.translate("MainWindow", u"Patients Informations", None))
        self.teacher_pay.setText(QCoreApplication.translate("MainWindow", u"Patients History", None))
        self.teacher_trans.setText(QCoreApplication.translate("MainWindow", u"Prediction", None))
        self.settings_2.setText("")
        self.signout_2.setText("")
        self.pushButton.setText("")
        self.label.setText(QCoreApplication.translate("MainWindow", u"Hello, Doctor", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Welcome to your admin dashboard", None))
        self.lineEdit.setText("")
        self.lineEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Search Here .....", None))
        self.label_6.setText("")
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"Dashboard", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"Patients Info", None))
        self.label_19.setText(QCoreApplication.translate("MainWindow", u"Welcome to the patient information page", None))
        ___qtablewidgetitem = self.patient_info_table.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"ID", None));
        ___qtablewidgetitem1 = self.patient_info_table.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"Full Name", None));
        ___qtablewidgetitem2 = self.patient_info_table.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"Email", None));
        ___qtablewidgetitem3 = self.patient_info_table.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"Gender", None));
        ___qtablewidgetitem4 = self.patient_info_table.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("MainWindow", u"Date of Birth", None));
        ___qtablewidgetitem5 = self.patient_info_table.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("MainWindow", u"Last Visit", None));
        ___qtablewidgetitem6 = self.patient_info_table.horizontalHeaderItem(6)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("MainWindow", u"Phone Number", None));
        ___qtablewidgetitem7 = self.patient_info_table.horizontalHeaderItem(7)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("MainWindow", u"Age", None));
        ___qtablewidgetitem8 = self.patient_info_table.horizontalHeaderItem(8)
        ___qtablewidgetitem8.setText(QCoreApplication.translate("MainWindow", u"Actions", None));
        self.save_patient_table.setText(QCoreApplication.translate("MainWindow", u"Add Patient", None))
        self.export_excel.setText(QCoreApplication.translate("MainWindow", u"Export to Excel", None))
        self.export_pdf.setText(QCoreApplication.translate("MainWindow", u"Export to PDF", None))
        self.gender_comboBox_table.setItemText(0, QCoreApplication.translate("MainWindow", u"Select Gender", None))
        self.gender_comboBox_table.setItemText(1, QCoreApplication.translate("MainWindow", u"Male", None))
        self.gender_comboBox_table.setItemText(2, QCoreApplication.translate("MainWindow", u"Female", None))

        self.search__table.setText("")
        self.search__table.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Search Patient .....", None))
        self.label_12.setText(QCoreApplication.translate("MainWindow", u"Students Payments", None))
        self.label_13.setText(QCoreApplication.translate("MainWindow", u"Students Transictions", None))
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"Teachers Info", None))
        self.label_14.setText(QCoreApplication.translate("MainWindow", u"Teachers Pay", None))
        self.label_15.setText(QCoreApplication.translate("MainWindow", u"Teachers Tans", None))
        self.label_16.setText(QCoreApplication.translate("MainWindow", u"Budget", None))
        self.label_17.setText(QCoreApplication.translate("MainWindow", u"Expenses", None))
        self.label_18.setText(QCoreApplication.translate("MainWindow", u"Business Overview", None))
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"Settings", None))
        self.label_11.setText(QCoreApplication.translate("MainWindow", u"Institution", None))
    # retranslateUi

