from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QMessageBox
from PyQt5.QtCore import pyqtSignal

import veriTabani



class YakinBilgileriniGuncellemePaneli(QtWidgets.QMainWindow):

    guncellendiSinyali = pyqtSignal()

    def __init__(self):
        super().__init__()

        try:
            uic.loadUi('yakinBilgileriniGuncellemePaneli.ui',self)
        except FileNotFoundError :
            print("Hata : .ui dosyası bulunamadi")

        self.bilgileriCek()
        self.degistir_butonu.clicked.connect(self.yakini_guncelle)

    def bilgileriCek(self):
        self.kisi_tc.setText(veriTabani.seciliHastaBilgisi.tc)
        self.kisi_adi.setText(veriTabani.seciliHastaBilgisi.ad)
        self.kisi_soyadi.setText(veriTabani.seciliHastaBilgisi.soyad)

        self.y_ad.setText(veriTabani.seciliHastaBilgisi.yakin_ad)
        self.y_soyad.setText(veriTabani.seciliHastaBilgisi.yakin_soyad)
        self.y_akraba_derecesi.setText(veriTabani.seciliHastaBilgisi.yakin_akraba_derecesi)
        self.y_tel.setText(veriTabani.seciliHastaBilgisi.yakin_tel)
        self.y_aciklama.setPlainText(veriTabani.seciliHastaBilgisi.yakin_aciklama)

    def hasta_bilgilerini_guncelle(self):
        veriTabani.seciliHastaBilgisi.yakin_ad = self.y_ad.text()
        veriTabani.seciliHastaBilgisi.yakin_soyad = self.y_soyad.text()
        veriTabani.seciliHastaBilgisi.yakin_akraba_derecesi = self.y_akraba_derecesi.text()
        veriTabani.seciliHastaBilgisi.yakin_tel = self.y_tel.text()
        veriTabani.seciliHastaBilgisi.yakin_aciklama = self.y_aciklama.toPlainText()

    def yakini_guncelle(self):

        soru = QMessageBox.question(self,"Onay Penceresi",
                                    "Hastanın Yakınının bilgilerini güncellemek istediğinize emin misiniz?",
                                    QMessageBox.Yes | QMessageBox.No,
                                    QMessageBox.No)

        if (soru == QMessageBox.Yes):
            veriTabani.vt.yakini_guncelle(self.kisi_tc.text(),self.y_ad.text(),self.y_soyad.text(),
                                          self.y_tel.text(),self.y_akraba_derecesi.text(),
                                          self.y_aciklama.toPlainText())
            self.hasta_bilgilerini_guncelle()
            self.guncellendiSinyali.emit()
            self.close()

        else:
            pass


