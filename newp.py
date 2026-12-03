from crud import create_product, read_product_by_name, update_product
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtGui import QDoubleValidator
from PyQt5.QtCore import QLocale
from mycodes import myToday

class Ui_newProduct(object):
    def mySignals(self):
        self.pushButton.clicked.connect(self.addToDB)

    def addToDB(self):
        myName = self.lineEdit_Name.text().title()
        myPrice = float(self.lineEdit_Price.text())

        pid = read_product_by_name(myName)

        if not pid:
            create_product(name=myName, price=myPrice)
            self.label_MSG.setText(f'{myName} added at price: ({myPrice}).')
            QtCore.QTimer.singleShot(3000, self.label_MSG.clear)
        else:
            update_product(id=pid, price=myPrice)
            self.label_MSG.setText(f'{myName} price updated to: ({myPrice}).')
            QtCore.QTimer.singleShot(3000, self.label_MSG.clear)

    def setupUi(self, newProduct):
        newProduct.setObjectName("newProduct")
        newProduct.resize(260, 230)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Fixed, QtWidgets.QSizePolicy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(newProduct.sizePolicy().hasHeightForWidth())
        newProduct.setSizePolicy(sizePolicy)
        newProduct.setMinimumSize(QtCore.QSize(260, 230))
        newProduct.setMaximumSize(QtCore.QSize(260, 230))
        font = QtGui.QFont()
        font.setPointSize(8)
        newProduct.setFont(font)
        self.lineEdit_Name = QtWidgets.QLineEdit(newProduct)
        self.lineEdit_Name.setGeometry(QtCore.QRect(70, 20, 180, 30))
        self.lineEdit_Name.setMinimumSize(QtCore.QSize(180, 30))
        self.lineEdit_Name.setMaximumSize(QtCore.QSize(30, 16777215))
        self.lineEdit_Name.setObjectName("lineEdit_Name")
        self.lineEdit_Price = QtWidgets.QLineEdit(newProduct)
        self.lineEdit_Price.setGeometry(QtCore.QRect(70, 70, 180, 30))
        self.lineEdit_Price.setMinimumSize(QtCore.QSize(180, 30))
        self.lineEdit_Price.setMaximumSize(QtCore.QSize(180, 30))
        self.lineEdit_Price.setObjectName("lineEdit_Price")
        validator = QDoubleValidator(0.0, 999999999.99, 2)
        validator.setNotation(QDoubleValidator.StandardNotation)
        validator.setLocale(QLocale(QLocale.English))
        self.lineEdit_Price.setValidator(validator)
        self.label_Name = QtWidgets.QLabel(newProduct)
        self.label_Name.setGeometry(QtCore.QRect(20, 24, 40, 20))
        self.label_Name.setMinimumSize(QtCore.QSize(40, 20))
        self.label_Name.setMaximumSize(QtCore.QSize(40, 20))
        self.label_Name.setObjectName("label_Name")
        self.label_Price = QtWidgets.QLabel(newProduct)
        self.label_Price.setGeometry(QtCore.QRect(20, 74, 40, 20))
        self.label_Price.setMinimumSize(QtCore.QSize(40, 20))
        self.label_Price.setMaximumSize(QtCore.QSize(40, 20))
        self.label_Price.setObjectName("label_Price")
        self.pushButton = QtWidgets.QPushButton(newProduct)
        self.pushButton.setGeometry(QtCore.QRect(20, 120, 230, 40))
        self.pushButton.setMinimumSize(QtCore.QSize(230, 40))
        self.pushButton.setMaximumSize(QtCore.QSize(230, 40))
        self.pushButton.setObjectName("pushButton")
        self.label_MSG = QtWidgets.QLabel(newProduct)
        self.label_MSG.setGeometry(QtCore.QRect(20, 180, 230, 30))
        self.label_MSG.setMinimumSize(QtCore.QSize(230, 30))
        self.label_MSG.setMaximumSize(QtCore.QSize(230, 30))
        self.label_MSG.setText("")
        self.label_MSG.setAlignment(QtCore.Qt.AlignCenter)
        self.label_MSG.setObjectName("label_MSG")

        self.retranslateUi(newProduct)
        QtCore.QMetaObject.connectSlotsByName(newProduct)
        self.mySignals()

    def retranslateUi(self, newProduct):
        _translate = QtCore.QCoreApplication.translate
        newProduct.setWindowTitle(_translate("newProduct", "New" + myToday()))
        self.label_Name.setText(_translate("newProduct", "Name:"))
        self.label_Price.setText(_translate("newProduct", "Price:"))
        self.pushButton.setText(_translate("newProduct", "Add To Data Base"))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    newProduct = QtWidgets.QDialog()
    ui = Ui_newProduct()
    ui.setupUi(newProduct)
    newProduct.show()
    sys.exit(app.exec_())