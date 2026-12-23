from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QMessageBox
from PyQt5.QtCore import pyqtSignal

import veriTabani



class AdresDegistirmePaneli(QtWidgets.QMainWindow):

    guncellendiSinyali = pyqtSignal()

    def __init__(self):
        super().__init__()

        try:
            uic.loadUi('adresDegistirmePaneli.ui',self)
        except FileNotFoundError :
            print("Hata : .ui dosyası bulunamadi")

        self.bilgileriCek()
        self.degistir_butonu.clicked.connect(self.adresi_guncelle)

    def bilgileriCek(self):
        self.kisi_tc.setText(veriTabani.seciliHastaBilgisi.tc)
        self.kisi_adi.setText(veriTabani.seciliHastaBilgisi.ad)
        self.kisi_soyadi.setText(veriTabani.seciliHastaBilgisi.soyad)

        self.il.setText(veriTabani.seciliHastaBilgisi.il)
        self.ilce.setText(veriTabani.seciliHastaBilgisi.ilce)
        self.mahalle.setText(veriTabani.seciliHastaBilgisi.mahalle)
        self.cadde.setText(veriTabani.seciliHastaBilgisi.cadde)
        self.apartman_adi.setText(veriTabani.seciliHastaBilgisi.apartman_adi)
        self.dis_kapi_no.setText(veriTabani.seciliHastaBilgisi.dis_kapi_no)
        self.ic_kapi_no.setText(veriTabani.seciliHastaBilgisi.ic_kapi_no)

    def hasta_bilgilerini_guncelle(self):
        veriTabani.seciliHastaBilgisi.il = self.il.text()
        veriTabani.seciliHastaBilgisi.ilce = self.ilce.text()
        veriTabani.seciliHastaBilgisi.mahalle = self.mahalle.text()
        veriTabani.seciliHastaBilgisi.cadde = self.cadde.text()
        veriTabani.seciliHastaBilgisi.apartman_adi = self.apartman_adi.text()
        veriTabani.seciliHastaBilgisi.dis_kapi_no = self.dis_kapi_no.text()
        veriTabani.seciliHastaBilgisi.ic_kapi_no = self.ic_kapi_no.text()

    def adresi_guncelle(self):

        soru = QMessageBox.question(self,"Onay Penceresi",
                                    "Adres bilgilerini güncellemek istediğinize emin misiniz?",
                                    QMessageBox.Yes | QMessageBox.No,
                                    QMessageBox.No)

        if (soru == QMessageBox.Yes):
            veriTabani.vt.adres_guncelle(self.kisi_tc.text(),self.il.text(),self.ilce.text(),
                                         self.mahalle.text(),self.cadde.text(),self.apartman_adi.text(),
                                         self.dis_kapi_no.text(),self.ic_kapi_no.text())
            self.hasta_bilgilerini_guncelle()
            self.guncellendiSinyali.emit()
            self.close()

        else:
            pass


