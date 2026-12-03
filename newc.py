from PyQt5 import QtCore, QtGui, QtWidgets
from fileDialog import FileOpenDialog
from crud import create_customer
from time import time


class Ui_Dialog_NCustomer(object):
    def __init__(self):
        self.cid = -1
        self.myFileName = ''

    def mySignals(self):
        self.pushButton.clicked.connect(self.saveCustomer)
        self.toolButton.clicked.connect(self.openPic)

    def openPic(self):
        op = FileOpenDialog()
        fileName = op.openFileNameDialog()
        self.myFileName = f"pic\\{time()}{fileName[fileName.rfind('_'):]}"
        with open(fileName , "rb") as f1:
            with open(self.myFileName , "wb") as f2:
                f2.write(f1.read())
        self.label_Pic.setPixmap(QtGui.QPixmap(self.myFileName))
        

    def saveCustomer(self):
        myName = self.lineEdit_Name.text()
        myPhone = self.lineEdit_Phone.text()
        if myName and myPhone and self.myFileName:
            self.cid = create_customer(name=myName , phone=myPhone , photo=self.myFileName)

    def setupUi(self, Dialog_NCustomer):
        Dialog_NCustomer.setObjectName("Dialog_NCustomer")
        Dialog_NCustomer.resize(410, 215)
        Dialog_NCustomer.setMinimumSize(QtCore.QSize(410, 215))
        Dialog_NCustomer.setMaximumSize(QtCore.QSize(410, 215))
        self.pushButton = QtWidgets.QPushButton(Dialog_NCustomer)
        self.pushButton.setGeometry(QtCore.QRect(10, 140, 210, 40))
        self.pushButton.setMinimumSize(QtCore.QSize(210, 40))
        self.pushButton.setMaximumSize(QtCore.QSize(210, 40))
        font = QtGui.QFont()
        font.setPointSize(9)
        self.pushButton.setFont(font)
        self.pushButton.setObjectName("pushButton")
        self.label_Name = QtWidgets.QLabel(Dialog_NCustomer)
        self.label_Name.setGeometry(QtCore.QRect(10, 24, 40, 20))
        self.label_Name.setMinimumSize(QtCore.QSize(40, 20))
        self.label_Name.setMaximumSize(QtCore.QSize(40, 20))
        self.label_Name.setObjectName("label_Name")
        self.lineEdit_Name = QtWidgets.QLineEdit(Dialog_NCustomer)
        self.lineEdit_Name.setGeometry(QtCore.QRect(60, 20, 162, 30))
        self.lineEdit_Name.setMinimumSize(QtCore.QSize(162, 30))
        self.lineEdit_Name.setMaximumSize(QtCore.QSize(162, 30))
        self.lineEdit_Name.setObjectName("lineEdit_Name")
        self.label_Pic = QtWidgets.QLabel(Dialog_NCustomer)
        self.label_Pic.setGeometry(QtCore.QRect(240, 20, 160, 160))
        self.label_Pic.setMinimumSize(QtCore.QSize(160, 160))
        self.label_Pic.setMaximumSize(QtCore.QSize(160, 160))
        self.label_Pic.setText("")
        self.label_Pic.setPixmap(QtGui.QPixmap("pic/images (1).png"))
        self.label_Pic.setScaledContents(False)
        self.label_Pic.setAlignment(QtCore.Qt.AlignCenter)
        self.label_Pic.setObjectName("label_Pic")
        self.toolButton = QtWidgets.QToolButton(Dialog_NCustomer)
        self.toolButton.setGeometry(QtCore.QRect(380, 160, 20, 20))
        self.toolButton.setMinimumSize(QtCore.QSize(20, 20))
        self.toolButton.setMaximumSize(QtCore.QSize(20, 20))
        self.toolButton.setObjectName("toolButton")
        self.label_Phone = QtWidgets.QLabel(Dialog_NCustomer)
        self.label_Phone.setGeometry(QtCore.QRect(10, 84, 40, 20))
        self.label_Phone.setMinimumSize(QtCore.QSize(40, 20))
        self.label_Phone.setMaximumSize(QtCore.QSize(40, 20))
        self.label_Phone.setObjectName("label_Phone")
        self.lineEdit_Phone = QtWidgets.QLineEdit(Dialog_NCustomer)
        self.lineEdit_Phone.setGeometry(QtCore.QRect(60, 80, 162, 30))
        self.lineEdit_Phone.setMinimumSize(QtCore.QSize(162, 30))
        self.lineEdit_Phone.setMaximumSize(QtCore.QSize(162, 30))
        self.lineEdit_Phone.setObjectName("lineEdit_Phone")

        self.retranslateUi(Dialog_NCustomer)
        QtCore.QMetaObject.connectSlotsByName(Dialog_NCustomer)
        self.mySignals()

    def retranslateUi(self, Dialog_NCustomer):
        _translate = QtCore.QCoreApplication.translate
        Dialog_NCustomer.setWindowTitle(_translate("Dialog_NCustomer", "Dialog"))
        self.pushButton.setText(_translate("Dialog_NCustomer", "Add"))
        self.label_Name.setText(_translate("Dialog_NCustomer", "Name:"))
        self.toolButton.setText(_translate("Dialog_NCustomer", "..."))
        self.label_Phone.setText(_translate("Dialog_NCustomer", "Phone:"))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Dialog_NCustomer = QtWidgets.QDialog()
    ui = Ui_Dialog_NCustomer()
    ui.setupUi(Dialog_NCustomer)
    Dialog_NCustomer.show()
    sys.exit(app.exec_())
