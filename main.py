from crud import read_all_products, create_factor, update_factor, create_factor_all_detals, delete_factor_detals
from PyQt5 import QtCore, QtGui, QtWidgets
from mycodes import myToday
import newp
import newc


class Ui_MainWindow(object):
    def __init__(self):
        self.factorItems = []
        self.cid = -1
        self.fid = -1


    def mySignals(self):
        self.pushButton_Add.clicked.connect(self.addToFactor)
        self.comboBox.currentIndexChanged.connect(self.enabledAddBtn)
        self.spinBox.valueChanged.connect(self.enabledAddBtn)
        self.tableWidget.clicked.connect(self.Add_Delete)
        self.actionExit.triggered.connect(exit)
        self.actionNew_factor.triggered.connect(self.newFactor)
        self.actionNew_Product.triggered.connect(self.newProduct)
        self.pushButton_Save.clicked.connect(self.saveFactor)
        self.actionNew_Customer.triggered.connect(self.NewCustomer)

    def NewCustomer(self):
        Dialog_NCustomer = QtWidgets.QDialog()
        ui = newc.Ui_Dialog_NCustomer()
        ui.setupUi(Dialog_NCustomer)
        ui.pushButton.clicked.connect(lambda: self.setCustomer(ui , Dialog_NCustomer))
        Dialog_NCustomer.exec_()

    def setCustomer(self , ui , dialog):
        if ui.cid != -1:
            self.cid = ui.cid
            self.lineEdit_ID.setText(str(self.cid))
            self.lineEdit_Name.setText(ui.lineEdit_Name.text())
            dialog.close()

    def saveFactor(self):
        if self.cid == -1:
            self.NewCustomer()
        if self.cid != -1:
            myTotal = float(self.lineEdit_Total.text())
            if self.fid == -1:
                self.fid = create_factor(cid=self.cid , date=myToday() , total=myTotal)
                myDetails = [(self.fid , Item['ID'] , Item['No'] , Item['Price'] , Item['Total']) for Item in self.factorItems]
                create_factor_all_detals(mylist=myDetails)
            else:
                update_factor(fid=self.fid , total=myTotal)
                delete_factor_detals(fid=self.fid)
                myDetails = [(self.fid , Item['ID'] , Item['No'] , Item['Price'] , Item['Total']) for Item in self.factorItems]
                create_factor_all_detals(mylist=myDetails)
            self.pushButton_Save.setEnabled(False)

    def newProduct(self):
        newProduct = QtWidgets.QDialog()
        ui = newp.Ui_newProduct()
        ui.setupUi(newProduct)
        newProduct.exec_()
        self.showComboBox()

    def newFactor(self):
        if not self.pushButton_Save.isEnabled():
            self.fid = -1
            self.cid = -1
            self.factorItems.clear()
            self.comboBox.setCurrentIndex(0)
            self.spinBox.setValue(0)
            self.showTable()

    def Add_Delete(self):
        row = self.tableWidget.currentRow()
        col = self.tableWidget.currentColumn()
        if col == 5:
            self.factorItems[row]['No'] += 1
            self.factorItems[row]['Total'] += self.factorItems[row]['Price']
        elif col == 6:
            self.factorItems[row]['No'] -= 1
            self.factorItems[row]['Total'] -= self.factorItems[row]['Price']
            if self.factorItems[row]['No'] == 0:
                self.factorItems.pop(row)

        self.showTable()
        self.pushButton_Save.setEnabled(True)

    def enabledAddBtn(self):
        self.pushButton_Add.setEnabled(self.comboBox.currentIndex() and self.spinBox.value())

    def addToFactor(self):
        index = self.comboBox.currentIndex()
        newItem = {
                    'ID':self.productlist[index]['ID'] ,
                    'Name':self.productlist[index]['Name'] ,
                    'Price':self.productlist[index]['Price'],
                    'No':self.spinBox.value() ,
                    'Total':self.productlist[index]['Price'] * self.spinBox.value()
                    }
        for item in self.factorItems:
            if item["ID"] == newItem["ID"]:
                item["No"] += self.spinBox.value()
                item["Total"] = item["Price"] * item["No"]
                break
        else:
            self.factorItems.append(newItem)
        self.showTable()
        self.comboBox.setCurrentIndex(0)
        self.spinBox.setValue(0)
        self.pushButton_Save.setEnabled(True)

    def showComboBox(self):
        data = read_all_products()
        
        self.productlist= [{'ID':item[0] , 'Name':item[1] , 'Price':item[2]} for item in data]
        self.productlist.insert(0 , {'ID':-1 , 'Name':'' , 'Price':0})
        self.comboBox.clear()

        for item in self.productlist:
            self.comboBox.addItem(item['Name'])


    def showTable(self):
        Total = sum([item['Total'] for item in self.factorItems])
        self.lineEdit_Total.setText(str(Total))
        colNames = ['ID', 'Name', 'Price', 'No', 'Total', 'Add', 'Delete']
        rowCount = len(self.factorItems)
        colCount = len(colNames)
        self.tableWidget.setColumnCount(colCount)
        self.tableWidget.setRowCount(rowCount)

        # تعریف فونت بولد
        font = QtGui.QFont()
        font.setBold(True)
        font.setWeight(75)

        # تعریف شماره سطر ها
        for row in range(rowCount):
            item = QtWidgets.QTableWidgetItem()
            item.setFont(font)
            item.setText(str(row+1))
            self.tableWidget.setVerticalHeaderItem(row, item)

        # تعریف عنوان ستون ها
        for col , colName in enumerate(colNames):
            item = QtWidgets.QTableWidgetItem()
            item.setFont(font)
            item.setText(colName)
            self.tableWidget.setHorizontalHeaderItem(col, item)

        # پر کردن جدول با محتوای فاکتور آیتم
        for row in range(rowCount):
            for col in range(colCount-2):
                item = QtWidgets.QTableWidgetItem()
                item.setTextAlignment(QtCore.Qt.AlignCenter)
                item.setFont(font)
                item.setText(str(self.factorItems[row][colNames[col]]))
                self.tableWidget.setItem(row , col , item)
                item.setFlags(QtCore.Qt.NoItemFlags)
        
        # دکمه اضافه کردن
        for row in range(rowCount):
            item = QtWidgets.QTableWidgetItem()
            item.setTextAlignment(QtCore.Qt.AlignCenter)
            icon = QtGui.QIcon()
            icon.addPixmap(QtGui.QPixmap("C:/Users/Toplaptos.ir/Pictures/Saved Pictures/Add (1).png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
            item.setIcon(icon)
            item.setFlags(QtCore.Qt.ItemIsEnabled)
            item.setText('Add')
            self.tableWidget.setItem(row, 5, item)

        #دکمه حذف کردن 
        for row in range(rowCount):
            item = QtWidgets.QTableWidgetItem()
            item.setTextAlignment(QtCore.Qt.AlignCenter)
            icon = QtGui.QIcon()
            icon.addPixmap(QtGui.QPixmap("C:/Users/Toplaptos.ir/Pictures/Saved Pictures/Delete (1).png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
            item.setIcon(icon)
            item.setFlags(QtCore.Qt.ItemIsEnabled)
            item.setText('Del')
            self.tableWidget.setItem(row, 6, item)
            

    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(940, 790)
        MainWindow.setMinimumSize(QtCore.QSize(940, 790))
        MainWindow.setMaximumSize(QtCore.QSize(940, 790))
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.groupBox_Customer = QtWidgets.QGroupBox(self.centralwidget)
        self.groupBox_Customer.setGeometry(QtCore.QRect(9, 10, 910, 70))
        self.groupBox_Customer.setMinimumSize(QtCore.QSize(910, 70))
        self.groupBox_Customer.setMaximumSize(QtCore.QSize(850, 70))
        self.groupBox_Customer.setObjectName("groupBox_Customer")
        self.label_N1 = QtWidgets.QLabel(self.groupBox_Customer)
        self.label_N1.setGeometry(QtCore.QRect(14, 20, 50, 30))
        self.label_N1.setMinimumSize(QtCore.QSize(50, 30))
        self.label_N1.setMaximumSize(QtCore.QSize(50, 30))
        self.label_N1.setObjectName("label_N1")
        self.label_ID = QtWidgets.QLabel(self.groupBox_Customer)
        self.label_ID.setGeometry(QtCore.QRect(500, 20, 30, 30))
        self.label_ID.setMinimumSize(QtCore.QSize(30, 30))
        self.label_ID.setMaximumSize(QtCore.QSize(30, 30))
        self.label_ID.setObjectName("label_ID")
        self.lineEdit_Name = QtWidgets.QLineEdit(self.groupBox_Customer)
        self.lineEdit_Name.setEnabled(False)
        self.lineEdit_Name.setGeometry(QtCore.QRect(80, 22, 300, 32))
        self.lineEdit_Name.setMinimumSize(QtCore.QSize(300, 32))
        self.lineEdit_Name.setMaximumSize(QtCore.QSize(300, 32))
        self.lineEdit_Name.setReadOnly(True)
        self.lineEdit_Name.setObjectName("lineEdit_Name")
        self.lineEdit_ID = QtWidgets.QLineEdit(self.groupBox_Customer)
        self.lineEdit_ID.setEnabled(False)
        self.lineEdit_ID.setGeometry(QtCore.QRect(550, 22, 320, 32))
        self.lineEdit_ID.setMinimumSize(QtCore.QSize(320, 32))
        self.lineEdit_ID.setMaximumSize(QtCore.QSize(320, 32))
        self.lineEdit_ID.setReadOnly(True)
        self.lineEdit_ID.setObjectName("lineEdit_ID")
        self.groupBox_Product = QtWidgets.QGroupBox(self.centralwidget)
        self.groupBox_Product.setGeometry(QtCore.QRect(10, 80, 910, 70))
        self.groupBox_Product.setMinimumSize(QtCore.QSize(910, 70))
        self.groupBox_Product.setMaximumSize(QtCore.QSize(850, 70))
        self.groupBox_Product.setObjectName("groupBox_Product")
        self.label_N2 = QtWidgets.QLabel(self.groupBox_Product)
        self.label_N2.setGeometry(QtCore.QRect(10, 26, 50, 30))
        self.label_N2.setMinimumSize(QtCore.QSize(50, 30))
        self.label_N2.setMaximumSize(QtCore.QSize(50, 30))
        self.label_N2.setObjectName("label_N2")
        self.comboBox = QtWidgets.QComboBox(self.groupBox_Product)
        self.comboBox.setGeometry(QtCore.QRect(70, 30, 280, 26))
        self.comboBox.setMinimumSize(QtCore.QSize(280, 26))
        self.comboBox.setMaximumSize(QtCore.QSize(280, 26))
        self.comboBox.setObjectName("comboBox")
        self.label_No = QtWidgets.QLabel(self.groupBox_Product)
        self.label_No.setGeometry(QtCore.QRect(430, 26, 30, 30))
        self.label_No.setMinimumSize(QtCore.QSize(30, 30))
        self.label_No.setMaximumSize(QtCore.QSize(30, 30))
        self.label_No.setObjectName("label_No")
        self.spinBox = QtWidgets.QSpinBox(self.groupBox_Product)
        self.spinBox.setGeometry(QtCore.QRect(470, 30, 50, 26))
        self.spinBox.setMinimumSize(QtCore.QSize(50, 26))
        self.spinBox.setMaximumSize(QtCore.QSize(50, 26))
        self.spinBox.setObjectName("spinBox")
        self.pushButton_Add = QtWidgets.QPushButton(self.groupBox_Product)
        self.pushButton_Add.setGeometry(QtCore.QRect(590, 20, 300, 40))
        self.pushButton_Add.setMinimumSize(QtCore.QSize(300, 40))
        self.pushButton_Add.setMaximumSize(QtCore.QSize(300, 36))
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("C:/Users/Toplaptos.ir/Pictures/Saved Pictures/Add.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.pushButton_Add.setIcon(icon)
        self.pushButton_Add.setObjectName("pushButton_Add")
        self.tableWidget = QtWidgets.QTableWidget(self.centralwidget)
        self.tableWidget.setGeometry(QtCore.QRect(10, 160, 910, 450))
        self.tableWidget.setMinimumSize(QtCore.QSize(910, 450))
        self.tableWidget.setMaximumSize(QtCore.QSize(910, 450))
        self.tableWidget.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        self.tableWidget.setTabKeyNavigation(False)
        self.tableWidget.setProperty("showDropIndicator", False)
        self.tableWidget.setDragDropOverwriteMode(False)
        self.tableWidget.setSelectionMode(QtWidgets.QAbstractItemView.NoSelection)
        self.tableWidget.setObjectName("tableWidget")
        self.pushButton_Save = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_Save.setGeometry(QtCore.QRect(20, 630, 330, 65))
        self.pushButton_Save.setMinimumSize(QtCore.QSize(330, 65))
        self.pushButton_Save.setMaximumSize(QtCore.QSize(330, 65))
        self.pushButton_Save.setEnabled(False)
        icon3 = QtGui.QIcon()
        icon3.addPixmap(QtGui.QPixmap("C:/Users/Toplaptos.ir/Pictures/Saved Pictures/Save.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.pushButton_Save.setIcon(icon3)
        self.pushButton_Save.setObjectName("pushButton_Save")
        self.lineEdit_Total = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_Total.setGeometry(QtCore.QRect(610, 640, 230, 50))
        self.lineEdit_Total.setMinimumSize(QtCore.QSize(230, 50))
        self.lineEdit_Total.setMaximumSize(QtCore.QSize(230, 50))
        self.lineEdit_Total.setReadOnly(True)
        self.lineEdit_Total.setObjectName("lineEdit")
        self.label_Total = QtWidgets.QLabel(self.centralwidget)
        self.label_Total.setGeometry(QtCore.QRect(550, 650, 50, 30))
        self.label_Total.setMinimumSize(QtCore.QSize(50, 30))
        self.label_Total.setMaximumSize(QtCore.QSize(50, 30))
        self.label_Total.setObjectName("label_Total")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 940, 26))
        self.menubar.setObjectName("menubar")
        self.menuFile = QtWidgets.QMenu(self.menubar)
        self.menuFile.setObjectName("menuFile")
        self.menuCustomer = QtWidgets.QMenu(self.menubar)
        self.menuCustomer.setObjectName("menuCustomer")
        self.menuCustomer_2 = QtWidgets.QMenu(self.menuCustomer)
        self.menuCustomer_2.setObjectName("menuCustomer_2")
        self.menuProduct = QtWidgets.QMenu(self.menuCustomer)
        self.menuProduct.setObjectName("menuProduct")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)
        self.actionNew_factor = QtWidgets.QAction(MainWindow)
        self.actionNew_factor.setObjectName("actionNew_factor")
        self.actionOpen_factor = QtWidgets.QAction(MainWindow)
        self.actionOpen_factor.setObjectName("actionOpen_factor")
        self.actionSave_factor = QtWidgets.QAction(MainWindow)
        self.actionSave_factor.setIcon(icon3)
        self.actionSave_factor.setObjectName("actionSave_factor")
        self.actionExit = QtWidgets.QAction(MainWindow)
        self.actionExit.setObjectName("actionExit")
        self.actionNew_Customer = QtWidgets.QAction(MainWindow)
        self.actionNew_Customer.setObjectName("actionNew_Customer")
        self.actionFind_Customer = QtWidgets.QAction(MainWindow)
        self.actionFind_Customer.setObjectName("actionFind_Customer")
        self.actionNew_Product = QtWidgets.QAction(MainWindow)
        self.actionNew_Product.setObjectName("actionNew_Product")
        self.actionEdit_Product = QtWidgets.QAction(MainWindow)
        self.actionEdit_Product.setObjectName("actionEdit_Product")
        self.menuFile.addAction(self.actionNew_factor)
        self.menuFile.addAction(self.actionOpen_factor)
        self.menuFile.addAction(self.actionSave_factor)
        self.menuFile.addSeparator()
        self.menuFile.addAction(self.actionExit)
        self.menuCustomer_2.addAction(self.actionNew_Customer)
        self.menuCustomer_2.addAction(self.actionFind_Customer)
        self.menuProduct.addAction(self.actionNew_Product)
        self.menuProduct.addAction(self.actionEdit_Product)
        self.menuCustomer.addAction(self.menuCustomer_2.menuAction())
        self.menuCustomer.addAction(self.menuProduct.menuAction())
        self.menubar.addAction(self.menuFile.menuAction())
        self.menubar.addAction(self.menuCustomer.menuAction())

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        self.showComboBox()
        self.showTable()
        self.mySignals()
        self.pushButton_Add.setEnabled(False)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.groupBox_Customer.setTitle(_translate("MainWindow", "Customer"))
        self.label_N1.setText(_translate("MainWindow", "Name :"))
        self.label_ID.setText(_translate("MainWindow", "ID :"))
        self.groupBox_Product.setTitle(_translate("MainWindow", "Product"))
        self.label_N2.setText(_translate("MainWindow", "Name :"))
        self.label_No.setText(_translate("MainWindow", "No :"))
        self.pushButton_Add.setText(_translate("MainWindow", "Add"))
        self.pushButton_Save.setText(_translate("MainWindow", "Save"))
        self.label_Total.setText(_translate("MainWindow", "Total :"))
        self.menuFile.setTitle(_translate("MainWindow", "File"))
        self.menuCustomer.setTitle(_translate("MainWindow", "Other"))
        self.menuCustomer_2.setTitle(_translate("MainWindow", "Customer"))
        self.menuProduct.setTitle(_translate("MainWindow", "Product"))
        self.actionNew_factor.setText(_translate("MainWindow", "New factor"))
        self.actionOpen_factor.setText(_translate("MainWindow", "Open factor..."))
        self.actionSave_factor.setText(_translate("MainWindow", "Save factor"))
        self.actionExit.setText(_translate("MainWindow", "Exit"))
        self.actionNew_Customer.setText(_translate("MainWindow", "New Customer"))
        self.actionFind_Customer.setText(_translate("MainWindow", "Find Customer"))
        self.actionNew_Product.setText(_translate("MainWindow", "New Product"))
        self.actionEdit_Product.setText(_translate("MainWindow", "Edit Product"))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())
    