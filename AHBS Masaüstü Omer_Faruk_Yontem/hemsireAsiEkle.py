from PyQt5 import QtWidgets, uic
from PyQt5.QtCore import pyqtSignal
from PyQt5.QtWidgets import QMessageBox
from datetime import datetime
import veriTabani

from PyQt5.QtWidgets import QCompleter
from PyQt5.QtCore import Qt, QSortFilterProxyModel


class HemsireAsiEkle(QtWidgets.QMainWindow):
    guncellendiSinyaliHemsireAsi = pyqtSignal()

    def __init__(self):
        super().__init__()
        # 1. ADIM: Qt Designer'da yaptığın tasarımı yüklüyoruz
        try:
            uic.loadUi('hemsireAsiEkle.ui', self)
        except FileNotFoundError :
            print("Hata : .ui dosyası bulunamadi")

        self.kisiBilgileriDoldur()
        self.iptal_butonu.clicked.connect(self.close)
        self.kaydet_butonu.clicked.connect(self.asi_ekle_fonksiyonu)
        self.cb_asi.currentTextChanged.connect(self.asi_adi.setText)
        self.cb_asi_ara()


    def kisiBilgileriDoldur(self):
        self.tarih.setText(datetime.now().strftime("%Y-%m-%d"))
        self.kisi_tc.setText(veriTabani.seciliHastaBilgisi.tc)
        self.kisi_adi.setText(veriTabani.seciliHastaBilgisi.ad)
        self.kisi_soyadi.setText(veriTabani.seciliHastaBilgisi.soyad)
        self.kisi_cinsiyet.setText(veriTabani.seciliHastaBilgisi.cinsiyet)
        self.kisi_kan.setText(veriTabani.seciliHastaBilgisi.kan_grubu)
        self.kisi_tel.setText(veriTabani.seciliHastaBilgisi.telefon_no)
        self.kisi_dogum_tarihi.setText(veriTabani.seciliHastaBilgisi.dogum_tarihi)
        self.kisi_medeni_hal.setText(veriTabani.seciliHastaBilgisi.medeni_hal)


    def asi_ekle_fonksiyonu(self):
        soru = QMessageBox.question(self,"Onay Penceresi",
                                    "Bireye bu aşıyı yapmak istediğinize emin misiniz?",
                                    QMessageBox.Yes | QMessageBox.No,
                                    QMessageBox.No)

        if (soru == QMessageBox.Yes):
            veriTabani.vt.asi_ekle_hemsire(self.asi_adi.text(),self.tarih.text(),veriTabani.seciliHastaBilgisi.kisi_no)
            self.guncellendiSinyaliHemsireAsi.emit()#asik eklendiği zaman hekimAsiKarti (panelinde/sınıfında) tetiklenir
            self.close()
        else:
            pass

    def cb_asi_ara(self):
        # ================= AŞI ARAMA (İçinde Geçenler) =================
        self.cb_asi.setEditable(True)
        self.cb_asi.lineEdit().setPlaceholderText("Aşı ara...")

        asi_tamamlayici = QCompleter(self)
        asi_tamamlayici.setCaseSensitivity(Qt.CaseInsensitive)

        # Sadece başlayanları değil, kelimenin içinde geçenleri de listeler
        asi_tamamlayici.setFilterMode(Qt.MatchContains)

        asi_tamamlayici.setModel(self.cb_asi.model())
        self.cb_asi.setCompleter(asi_tamamlayici)