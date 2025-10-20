# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'index.ui'
##
## Created by: Qt User Interface Compiler version 6.9.1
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
        MainWindow.resize(1233, 728)
        MainWindow.setMinimumSize(QSize(0, 728))
        MainWindow.setMaximumSize(QSize(16777215, 728))
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.layoutWidget = QWidget(self.centralwidget)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.layoutWidget.setGeometry(QRect(-7, -8, 1273, 881))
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
        self.label_4.setMaximumSize(QSize(45, 45))
        self.label_4.setPixmap(QPixmap(u":/icons/lgoogo.png"))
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

        self.signout_1 = QPushButton(self.icon_only_widget)
        self.signout_1.setObjectName(u"signout_1")
        self.signout_1.setStyleSheet(u"border:none;")
        icon4 = QIcon()
        icon4.addFile(u":/icons/signoutsmall1.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        icon4.addFile(u":/icons/signoutsmall2.png", QSize(), QIcon.Mode.Normal, QIcon.State.On)
        self.signout_1.setIcon(icon4)
        self.signout_1.setIconSize(QSize(100, 17))
        self.signout_1.setCheckable(True)
        self.signout_1.setAutoExclusive(True)

        self.verticalLayout_12.addWidget(self.signout_1)

        self.verticalLayout_10 = QVBoxLayout()
        self.verticalLayout_10.setSpacing(30)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.verticalLayout_10.setContentsMargins(-1, -1, -1, 150)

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
        self.label_2.setMaximumSize(QSize(45, 45))
        self.label_2.setPixmap(QPixmap(u":/icons/lgoogo.png"))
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
        self.dashboard_2.setMinimumSize(QSize(206, 0))
        self.dashboard_2.setMaximumSize(QSize(206, 16777215))
        self.dashboard_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.dashboard_2.setStyleSheet(u"QPushButton{\n"
"padding-left:-60px;\n"
"}\n"
"QPushButton:checked{\n"
"background-color:white;\n"
"border-radius:3px;\n"
"}")
        icon5 = QIcon()
        icon5.addFile(u":/icons/stattttttts1.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        icon5.addFile(u":/icons/stat2.png", QSize(), QIcon.Mode.Normal, QIcon.State.On)
        self.dashboard_2.setIcon(icon5)
        self.dashboard_2.setIconSize(QSize(100, 60))
        self.dashboard_2.setCheckable(True)
        self.dashboard_2.setAutoExclusive(True)

        self.verticalLayout_7.addWidget(self.dashboard_2)

        self.institution_2 = QPushButton(self.icon_text_widget)
        self.institution_2.setObjectName(u"institution_2")
        self.institution_2.setMinimumSize(QSize(206, 0))
        self.institution_2.setMaximumSize(QSize(206, 16777215))
        self.institution_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.institution_2.setStyleSheet(u"QPushButton{\n"
"padding-left:-67px;\n"
"}\n"
"QPushButton:checked{\n"
"background-color:white;\n"
"border-radius:3px;\n"
"}")
        icon6 = QIcon()
        icon6.addFile(u":/icons/est.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        icon6.addFile(u":/icons/est2.png", QSize(), QIcon.Mode.Normal, QIcon.State.On)
        self.institution_2.setIcon(icon6)
        self.institution_2.setIconSize(QSize(100, 60))
        self.institution_2.setCheckable(True)
        self.institution_2.setChecked(True)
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
        self.students_2.setMinimumSize(QSize(206, 0))
        self.students_2.setMaximumSize(QSize(206, 16777215))
        self.students_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.students_2.setStyleSheet(u"")
        icon7 = QIcon()
        icon7.addFile(u":/icons/mangge.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        icon7.addFile(u":/icons/managepaitnet.png", QSize(), QIcon.Mode.Normal, QIcon.State.On)
        self.students_2.setIcon(icon7)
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
        self.student_info.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.student_info.setStyleSheet(u"QPushButton {\n"
"    padding-left: 25px;   \n"
"}\n"
"\n"
"QPushButton:hover{\n"
"color:#006dd9;\n"
"}\n"
"")
        self.student_info.setCheckable(True)

        self.verticalLayout.addWidget(self.student_info, 0, Qt.AlignLeft)

        self.student_pay = QPushButton(self.students_dropdown)
        self.student_pay.setObjectName(u"student_pay")
        self.student_pay.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.student_pay.setStyleSheet(u"QPushButton {\n"
"    padding-left: 25px;   \n"
"}\n"
"QPushButton:hover{\n"
"color:#006dd9;\n"
"}\n"
"")
        self.student_pay.setCheckable(True)
        self.student_pay.setAutoExclusive(False)

        self.verticalLayout.addWidget(self.student_pay, 0, Qt.AlignLeft)

        self.student_trans = QPushButton(self.students_dropdown)
        self.student_trans.setObjectName(u"student_trans")
        self.student_trans.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.student_trans.setStyleSheet(u"QPushButton {\n"
"    padding-left: 25px;   \n"
"}\n"
"QPushButton:hover{\n"
"color:#006dd9;\n"
"}\n"
"")
        self.student_trans.setCheckable(True)
        self.student_trans.setAutoExclusive(False)

        self.verticalLayout.addWidget(self.student_trans, 0, Qt.AlignLeft)


        self.verticalLayout_4.addWidget(self.students_dropdown)


        self.verticalLayout_7.addWidget(self.students)


        self.verticalLayout_11.addLayout(self.verticalLayout_7)

        self.verticalSpacer = QSpacerItem(38, 86, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_11.addItem(self.verticalSpacer)

        self.signout_2 = QPushButton(self.icon_text_widget)
        self.signout_2.setObjectName(u"signout_2")
        self.signout_2.setStyleSheet(u"QPushButton{\n"
"padding-left:-60px;\n"
"}\n"
"QPushButton:checked{\n"
"background-color:white;\n"
"border-radius:3px;\n"
"}")
        icon8 = QIcon()
        icon8.addFile(u":/icons/signout2.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        icon8.addFile(u":/icons/signout1.png", QSize(), QIcon.Mode.Normal, QIcon.State.On)
        self.signout_2.setIcon(icon8)
        self.signout_2.setIconSize(QSize(100, 60))
        self.signout_2.setCheckable(True)
        self.signout_2.setAutoExclusive(True)

        self.verticalLayout_11.addWidget(self.signout_2)

        self.verticalLayout_8 = QVBoxLayout()
        self.verticalLayout_8.setSpacing(15)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(-1, -1, -1, 145)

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
        icon9 = QIcon()
        icon9.addFile(u":/icons/menu.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton.setIcon(icon9)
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
        self.label_6 = QLabel(self.header_widget)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setMaximumSize(QSize(70, 70))
        self.label_6.setPixmap(QPixmap(u":/icons/lkqsd.webp"))
        self.label_6.setScaledContents(True)

        self.horizontalLayout_3.addWidget(self.label_6)


        self.horizontalLayout_5.addLayout(self.horizontalLayout_3)


        self.verticalLayout_14.addWidget(self.header_widget)

        self.main_screen_widget = QWidget(self.layoutWidget)
        self.main_screen_widget.setObjectName(u"main_screen_widget")
        self.main_screen_widget.setMinimumSize(QSize(950, 741))
        self.main_screen_widget.setMaximumSize(QSize(950, 741))
        self.main_screen_widget.setStyleSheet(u"")
        self.stackedWidget = QStackedWidget(self.main_screen_widget)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.stackedWidget.setGeometry(QRect(9, 10, 981, 721))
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
        self.label_8.setGeometry(QRect(10, -20, 461, 71))
        font4 = QFont()
        font4.setPointSize(18)
        font4.setBold(True)
        self.label_8.setFont(font4)
        self.label_19 = QLabel(self.page_studentsinfo)
        self.label_19.setObjectName(u"label_19")
        self.label_19.setGeometry(QRect(10, 35, 301, 21))
        font5 = QFont()
        font5.setPointSize(10)
        font5.setBold(False)
        self.label_19.setFont(font5)
        self.patient_info_table = QTableWidget(self.page_studentsinfo)
        if (self.patient_info_table.columnCount() < 10):
            self.patient_info_table.setColumnCount(10)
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
        __qtablewidgetitem9 = QTableWidgetItem()
        self.patient_info_table.setHorizontalHeaderItem(9, __qtablewidgetitem9)
        self.patient_info_table.setObjectName(u"patient_info_table")
        self.patient_info_table.setGeometry(QRect(10, 170, 940, 400))
        self.patient_info_table.setMinimumSize(QSize(940, 400))
        self.patient_info_table.setMaximumSize(QSize(940, 400))
        self.patient_info_table.setStyleSheet(u"QHeaderView::section{\n"
"	font-weight:bold;\n"
"	background-color:#000;\n"
"\n"
"	color:#fff;\n"
"}\n"
"")
        self.patient_info_table.setAlternatingRowColors(True)
        self.layoutWidget1 = QWidget(self.page_studentsinfo)
        self.layoutWidget1.setObjectName(u"layoutWidget1")
        self.layoutWidget1.setGeometry(QRect(10, 60, 461, 41))
        self.horizontalLayout_6 = QHBoxLayout(self.layoutWidget1)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.save_patient_table = QPushButton(self.layoutWidget1)
        self.save_patient_table.setObjectName(u"save_patient_table")
        self.save_patient_table.setMinimumSize(QSize(0, 31))
        self.save_patient_table.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.save_patient_table.setStyleSheet(u"QPushButton{\n"
"	background-color:#006dd9;\n"
"	color:#fff;\n"
"	border :none;\n"
"	border-radius:8px;\n"
"	font-weight:bold;\n"
"	font-size:13px;\n"
"}\n"
"QPushButton:pressed {\n"
"                    padding-left: 2px;\n"
"                    padding-top: 2px;\n"
" }")
        icon10 = QIcon()
        icon10.addFile(u":/icons/add student.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.save_patient_table.setIcon(icon10)

        self.horizontalLayout_6.addWidget(self.save_patient_table)

        self.export_excel = QPushButton(self.layoutWidget1)
        self.export_excel.setObjectName(u"export_excel")
        self.export_excel.setMinimumSize(QSize(0, 31))
        self.export_excel.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.export_excel.setStyleSheet(u"QPushButton{\n"
"	background-color:#34d481;\n"
"	color:#fff;\n"
"	border :none;\n"
"	border-radius:8px;\n"
"	font-weight:bold;\n"
"	font-size:13px;\n"
"}\n"
"QPushButton:pressed {\n"
"                    padding-left: 2px;\n"
"                    padding-top: 2px;\n"
" }")
        icon11 = QIcon()
        icon11.addFile(u":/icons/excel.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.export_excel.setIcon(icon11)

        self.horizontalLayout_6.addWidget(self.export_excel)

        self.export_pdf = QPushButton(self.layoutWidget1)
        self.export_pdf.setObjectName(u"export_pdf")
        self.export_pdf.setMinimumSize(QSize(0, 31))
        self.export_pdf.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.export_pdf.setStyleSheet(u"QPushButton{\n"
"	background-color:#ff4e4e;\n"
"	color:#fff;\n"
"	border :none;\n"
"	border-radius:8px;\n"
"	font-weight:bold;\n"
"	font-size:13px;\n"
"}\n"
"QPushButton:pressed {\n"
"                    padding-left: 2px;\n"
"                    padding-top: 2px;\n"
" }")
        icon12 = QIcon()
        icon12.addFile(u":/icons/pdf.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.export_pdf.setIcon(icon12)

        self.horizontalLayout_6.addWidget(self.export_pdf)

        self.layoutWidget2 = QWidget(self.page_studentsinfo)
        self.layoutWidget2.setObjectName(u"layoutWidget2")
        self.layoutWidget2.setGeometry(QRect(10, 110, 531, 51))
        self.horizontalLayout_7 = QHBoxLayout(self.layoutWidget2)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.gender_comboBox_table = QComboBox(self.layoutWidget2)
        self.gender_comboBox_table.addItem("")
        self.gender_comboBox_table.addItem("")
        self.gender_comboBox_table.addItem("")
        self.gender_comboBox_table.setObjectName(u"gender_comboBox_table")
        self.gender_comboBox_table.setMinimumSize(QSize(146, 31))
        self.gender_comboBox_table.setMaximumSize(QSize(16777215, 31))
        self.gender_comboBox_table.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.gender_comboBox_table.setStyleSheet(u"QComboBox {"
    "    border: 2px solid #000;"        
    "    border-top-left-radius: 8px;"
    "    border-bottom-left-radius: 8px;"
    "    background: #ffffff;"           
    "    color: #000000;"                
    "    padding-left: 15px;"
    "    font-weight: bold;"
    "    selection-background-color: #2980B9;"
    "}")

        self.horizontalLayout_7.addWidget(self.gender_comboBox_table)

        self.search__table = QLineEdit(self.layoutWidget2)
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
        self.label_19.raise_()
        self.label_8.raise_()
        self.layoutWidget.raise_()
        self.layoutWidget.raise_()
        self.patient_info_table.raise_()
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
        self.label_14.setGeometry(QRect(10, -20, 461, 71))
        self.label_14.setFont(font4)
        self.layoutWidget_3 = QWidget(self.page_teacherpay)
        self.layoutWidget_3.setObjectName(u"layoutWidget_3")
        self.layoutWidget_3.setGeometry(QRect(10, 60, 531, 41))
        self.horizontalLayout_9 = QHBoxLayout(self.layoutWidget_3)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.horizontalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.save_patient_table_doctors = QPushButton(self.layoutWidget_3)
        self.save_patient_table_doctors.setObjectName(u"save_patient_table_doctors")
        self.save_patient_table_doctors.setMinimumSize(QSize(0, 31))
        self.save_patient_table_doctors.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.save_patient_table_doctors.setStyleSheet(u"QPushButton{\n"
"	background-color:#006dd9;\n"
"	color:#fff;\n"
"	border :none;\n"
"	border-radius:8px;\n"
"	font-weight:bold;\n"
"	font-size:13px;\n"
"}\n"
"QPushButton:pressed {\n"
"                    padding-left: 2px;\n"
"                    padding-top: 2px;\n"
" }")
        self.save_patient_table_doctors.setIcon(icon10)

        self.horizontalLayout_9.addWidget(self.save_patient_table_doctors)

        self.export_excel_doctors = QPushButton(self.layoutWidget_3)
        self.export_excel_doctors.setObjectName(u"export_excel_doctors")
        self.export_excel_doctors.setMinimumSize(QSize(0, 31))
        self.export_excel_doctors.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.export_excel_doctors.setStyleSheet(u"QPushButton{\n"
"	background-color:#34d481;\n"
"	color:#fff;\n"
"	border :none;\n"
"	border-radius:8px;\n"
"	font-weight:bold;\n"
"	font-size:13px;\n"
"}\n"
"QPushButton:pressed {\n"
"                    padding-left: 2px;\n"
"                    padding-top: 2px;\n"
" }")
        self.export_excel_doctors.setIcon(icon11)

        self.horizontalLayout_9.addWidget(self.export_excel_doctors)

        self.export_pdf_doctors = QPushButton(self.layoutWidget_3)
        self.export_pdf_doctors.setObjectName(u"export_pdf_doctors")
        self.export_pdf_doctors.setMinimumSize(QSize(0, 31))
        self.export_pdf_doctors.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.export_pdf_doctors.setStyleSheet(u"QPushButton{\n"
"	background-color:#ff4e4e;\n"
"	color:#fff;\n"
"	border :none;\n"
"	border-radius:8px;\n"
"	font-weight:bold;\n"
"	font-size:13px;\n"
"}\n"
"QPushButton:pressed {\n"
"                    padding-left: 2px;\n"
"                    padding-top: 2px;\n"
" }")
        self.export_pdf_doctors.setIcon(icon12)

        self.horizontalLayout_9.addWidget(self.export_pdf_doctors)

        self.label_20 = QLabel(self.page_teacherpay)
        self.label_20.setObjectName(u"label_20")
        self.label_20.setGeometry(QRect(10, 40, 301, 16))
        self.label_20.setFont(font5)
        self.patient_info_table_doctors = QTableWidget(self.page_teacherpay)
        if (self.patient_info_table_doctors.columnCount() < 8):
            self.patient_info_table_doctors.setColumnCount(8)
        __qtablewidgetitem10 = QTableWidgetItem()
        self.patient_info_table_doctors.setHorizontalHeaderItem(0, __qtablewidgetitem10)
        __qtablewidgetitem11 = QTableWidgetItem()
        self.patient_info_table_doctors.setHorizontalHeaderItem(1, __qtablewidgetitem11)
        __qtablewidgetitem12 = QTableWidgetItem()
        self.patient_info_table_doctors.setHorizontalHeaderItem(2, __qtablewidgetitem12)
        __qtablewidgetitem13 = QTableWidgetItem()
        self.patient_info_table_doctors.setHorizontalHeaderItem(3, __qtablewidgetitem13)
        __qtablewidgetitem14 = QTableWidgetItem()
        self.patient_info_table_doctors.setHorizontalHeaderItem(4, __qtablewidgetitem14)
        __qtablewidgetitem15 = QTableWidgetItem()
        self.patient_info_table_doctors.setHorizontalHeaderItem(5, __qtablewidgetitem15)
        __qtablewidgetitem16 = QTableWidgetItem()
        self.patient_info_table_doctors.setHorizontalHeaderItem(6, __qtablewidgetitem16)
        __qtablewidgetitem17 = QTableWidgetItem()
        self.patient_info_table_doctors.setHorizontalHeaderItem(7, __qtablewidgetitem17)
        self.patient_info_table_doctors.setObjectName(u"patient_info_table_doctors")
        self.patient_info_table_doctors.setGeometry(QRect(10, 170, 950, 400))
        self.patient_info_table_doctors.setMinimumSize(QSize(950, 400))
        self.patient_info_table_doctors.setMaximumSize(QSize(16777215, 400))
        self.patient_info_table_doctors.setStyleSheet(u"QHeaderView::section{\n"
"	font-weight:bold;\n"
"	background-color:#000;\n"
"	color:#fff;\n"
"}\n"
"QtableWidget{\n"
"	alternate-background-color:#B0EDFB;\n"
"	background-color:#f4f9fa;\n"
"}")
        self.patient_info_table_doctors.setAlternatingRowColors(True)
        self.layoutWidget_2 = QWidget(self.page_teacherpay)
        self.layoutWidget_2.setObjectName(u"layoutWidget_2")
        self.layoutWidget_2.setGeometry(QRect(10, 110, 531, 51))
        self.horizontalLayout_8 = QHBoxLayout(self.layoutWidget_2)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.gender_comboBox_table_doctors = QComboBox(self.layoutWidget_2)
        self.gender_comboBox_table_doctors.addItem("")
        self.gender_comboBox_table_doctors.addItem("")
        self.gender_comboBox_table_doctors.addItem("")
        self.gender_comboBox_table_doctors.addItem("")
        self.gender_comboBox_table_doctors.setObjectName(u"gender_comboBox_table_doctors")
        self.gender_comboBox_table_doctors.setMinimumSize(QSize(146, 31))
        self.gender_comboBox_table_doctors.setMaximumSize(QSize(16777215, 31))
        self.gender_comboBox_table_doctors.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.gender_comboBox_table_doctors.setStyleSheet(
    "QComboBox {"
    "    border: 2px solid #000;"       
    "    border-top-left-radius: 8px;"
    "    border-bottom-left-radius: 8px;"
    "    background: #ffffff;"           
    "    color: #000000;"               
    "    padding-left: 15px;"
    "    font-weight: bold;"
    "    selection-background-color: #2980B9;"
    "}"
)

        self.horizontalLayout_8.addWidget(self.gender_comboBox_table_doctors)

        self.search__table_doctors = QLineEdit(self.layoutWidget_2)
        self.search__table_doctors.setObjectName(u"search__table_doctors")
        self.search__table_doctors.setMinimumSize(QSize(0, 31))
        self.search__table_doctors.setMaximumSize(QSize(16777215, 31))
        self.search__table_doctors.setStyleSheet(u"QLineEdit{\n"
"padding-left:20px;\n"
"border:1px solid gray;\n"
"border-radius:10px;\n"
"}")

        self.horizontalLayout_8.addWidget(self.search__table_doctors)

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
        self.dashboard_2.toggled.connect(self.dashboard_1.setChecked)
        self.institution_2.toggled.connect(self.institution_1.setChecked)
        self.students_2.toggled.connect(self.students_1.setChecked)
        self.signout_2.toggled.connect(self.signout_1.setChecked)
        self.signout_1.toggled.connect(MainWindow.close)
        self.signout_2.toggled.connect(MainWindow.close)
        self.pushButton.toggled.connect(self.icon_text_widget.setHidden)
        self.pushButton.toggled.connect(self.icon_only_widget.setVisible)
        self.students_2.toggled.connect(self.students_dropdown.setVisible)

        self.stackedWidget.setCurrentIndex(5)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label_4.setText("")
        self.dashboard_1.setText("")
        self.institution_1.setText("")
        self.students_1.setText("")
        self.teachers_1.setText("")
        self.signout_1.setText("")
        self.label_2.setText("")
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"MRIDET", None))
        self.dashboard_2.setText("")
        self.institution_2.setText("")
        self.students_2.setText("")
        self.student_info.setText(QCoreApplication.translate("MainWindow", u"Patients Information", None))
        self.student_pay.setText(QCoreApplication.translate("MainWindow", u"Patients History", None))
        self.student_trans.setText(QCoreApplication.translate("MainWindow", u"Prediction", None))
        self.signout_2.setText("")
        self.pushButton.setText("")
        self.label.setText(QCoreApplication.translate("MainWindow", u"Hello, Doctor", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Welcome to your admin dashboard", None))
        self.label_6.setText("")
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"Dashboard", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"Patient Information", None))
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
        ___qtablewidgetitem8.setText(QCoreApplication.translate("MainWindow", u"Pathology", None));
        ___qtablewidgetitem9 = self.patient_info_table.horizontalHeaderItem(9)
        ___qtablewidgetitem9.setText(QCoreApplication.translate("MainWindow", u"Actions", None));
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
        self.label_14.setText(QCoreApplication.translate("MainWindow", u"Radiologist Information", None))
        self.save_patient_table_doctors.setText(QCoreApplication.translate("MainWindow", u"Add Radiologist", None))
        self.export_excel_doctors.setText(QCoreApplication.translate("MainWindow", u"Export to Excel", None))
        self.export_pdf_doctors.setText(QCoreApplication.translate("MainWindow", u"Export to PDF", None))
        self.label_20.setText(QCoreApplication.translate("MainWindow", u"Welcome to the doctors information page", None))
        ___qtablewidgetitem10 = self.patient_info_table_doctors.horizontalHeaderItem(0)
        ___qtablewidgetitem10.setText(QCoreApplication.translate("MainWindow", u"ID", None));
        ___qtablewidgetitem11 = self.patient_info_table_doctors.horizontalHeaderItem(1)
        ___qtablewidgetitem11.setText(QCoreApplication.translate("MainWindow", u"Full Name", None));
        ___qtablewidgetitem12 = self.patient_info_table_doctors.horizontalHeaderItem(2)
        ___qtablewidgetitem12.setText(QCoreApplication.translate("MainWindow", u"Email", None));
        ___qtablewidgetitem13 = self.patient_info_table_doctors.horizontalHeaderItem(3)
        ___qtablewidgetitem13.setText(QCoreApplication.translate("MainWindow", u"Adress", None));
        ___qtablewidgetitem14 = self.patient_info_table_doctors.horizontalHeaderItem(4)
        ___qtablewidgetitem14.setText(QCoreApplication.translate("MainWindow", u"Phone Number", None));
        ___qtablewidgetitem15 = self.patient_info_table_doctors.horizontalHeaderItem(5)
        ___qtablewidgetitem15.setText(QCoreApplication.translate("MainWindow", u"Specialty", None));
        ___qtablewidgetitem16 = self.patient_info_table_doctors.horizontalHeaderItem(6)
        ___qtablewidgetitem16.setText(QCoreApplication.translate("MainWindow", u"Department", None));
        ___qtablewidgetitem17 = self.patient_info_table_doctors.horizontalHeaderItem(7)
        ___qtablewidgetitem17.setText(QCoreApplication.translate("MainWindow", u"Actions", None));
        self.gender_comboBox_table_doctors.setItemText(0, QCoreApplication.translate("MainWindow", u"Select Specialty", None))
        self.gender_comboBox_table_doctors.setItemText(1, QCoreApplication.translate("MainWindow", u"Neurologist", None))
        self.gender_comboBox_table_doctors.setItemText(2, QCoreApplication.translate("MainWindow", u"Geriatrician", None))
        self.gender_comboBox_table_doctors.setItemText(3, QCoreApplication.translate("MainWindow", u"Physiatrist", None))

        self.search__table_doctors.setText("")
        self.search__table_doctors.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Search Doctors .....", None))
        self.label_15.setText(QCoreApplication.translate("MainWindow", u"Teachers Tans", None))
        self.label_16.setText(QCoreApplication.translate("MainWindow", u"Budget", None))
        self.label_17.setText(QCoreApplication.translate("MainWindow", u"Expenses", None))
        self.label_18.setText(QCoreApplication.translate("MainWindow", u"Business Overview", None))
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"Settings", None))
        self.label_11.setText(QCoreApplication.translate("MainWindow", u"Institution", None))
    # retranslateUi

