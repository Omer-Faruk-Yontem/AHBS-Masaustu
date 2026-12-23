from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QApplication
import admin.adminHemsirePaneli
import admin.adminDoktorPaneli
import girisEkrani
import veriTabani


class AdminAnaEkran(QtWidgets.QMainWindow):

    def __init__(self):
        super().__init__()
        # 1. ADIM: Qt Designer'da yaptığın tasarımı yüklüyoruz
        try:
            uic.loadUi('admin/adminAnaEkran.ui', self)
        except FileNotFoundError :
            print("Hata : .ui dosyası bulunamadi")
        self.adminBilgileriniGoster()

        self.doktor_butonu.clicked.connect(self.doktorPaneliFonksiyonu)
        self.hemsire_butonu.clicked.connect(self.hemsirePaneliFonksiyonu)
        self.oturum_butonu.clicked.connect(self.girisEkraninaDonFonksiyonu)

    def adminBilgileriniGoster(self):
        self.no.setText(str(veriTabani.admin.admin_no))
        self.ad.setText(veriTabani.admin.admin_adi)
        self.soyad.setText(veriTabani.admin.admin_soyadi)
        self.telefon.setText(veriTabani.admin.admin_telefon)
        self.eposta.setText(veriTabani.admin.admin_eposta)

    def girisEkraninaDonFonksiyonu(self):
        QApplication.closeAllWindows()
        self.giris = girisEkrani.GirisEkrani()
        self.giris.show()

    def doktorPaneliFonksiyonu(self):
        self.adminDoktorIslemleriPaneli = admin.adminDoktorPaneli.AdminDoktorPaneli()
        self.adminDoktorIslemleriPaneli.showMaximized()

    def hemsirePaneliFonksiyonu(self):
        self.adminHemsireIslemleriPaneli = admin.adminHemsirePaneli.AdminHemsirePaneli()
        self.adminHemsireIslemleriPaneli.showMaximized()