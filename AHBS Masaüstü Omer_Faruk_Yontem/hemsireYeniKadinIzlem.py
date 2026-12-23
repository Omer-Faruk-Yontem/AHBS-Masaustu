from PyQt5 import QtWidgets, uic
from PyQt5.QtCore import Qt, pyqtSignal
from datetime import datetime

from PyQt5.QtWidgets import QMessageBox

import veriTabani


class HemsireYeniKadinIzlem(QtWidgets.QMainWindow):

    guncellendiSinyaliYeniKadinIzlem = pyqtSignal()

    def __init__(self):
        super().__init__()
        # 1. ADIM: Qt Designer'da yaptığın tasarımı yüklüyoruz
        try:
            uic.loadUi('hemsireYeniKadinIzlem.ui', self)
        except FileNotFoundError :
            print("Hata : .ui dosyası bulunamadi")
        self.kisiBilgileriDoldur()

        self.cb_korunma.currentTextChanged.connect(self.korunma.setText)
        self.cb_adet.currentTextChanged.connect(self.adet.setText)
        self.cb_sigara.currentTextChanged.connect(self.sigara.setText)
        self.cb_alkol.currentTextChanged.connect(self.alkol.setText)


        self.iptal_butonu.clicked.connect(self.close)
        self.kaydet_butonu.clicked.connect(self.kadinIzlemiVeriTabaninaGonder)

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

    def korunma_yazdir(self, secilen_metin):
        if secilen_metin and secilen_metin != "Seçiniz...":
            self.korunma.setText(secilen_metin)
        else:
            self.korunma.clear()

    def kadinIzlemiVeriTabaninaGonder(self):
        h_izlem_tarihi = self.tarih.text()
        h_tansiyon = self.tansiyon.text()
        h_nabiz = self.nabiz.text()
        h_boy = self.boy.text()
        h_kilo = self.kilo.text()
        h_sigara_durumu = self.sigara.text()
        h_alkol_durumu = self.alkol.text()
        h_aciklama = self.aciklama.toPlainText()
        h_adet_durumu = self.adet.text()
        h_yasayan_cocuk_sayisi = self.yasayan_cocuk_sayisi.text()
        h_dusuk_sayisi = self.dusuk_sayisi.text()
        h_dogum_sayisi = self.dogum_sayisi.text()
        h_korunma_yontemi = self.korunma.text()

        soru = QMessageBox.question(self,"Onay Penceresi",
                                    "15-49 Kadin İzlem Formunu Onaylıyor musun?",
                                    QMessageBox.Yes | QMessageBox.No,
                                    QMessageBox.No)

        if (soru == QMessageBox.Yes):
            veriTabani.vt.kadinIzlemVeriTabaniKaydi(h_izlem_tarihi,h_tansiyon,h_nabiz,h_boy,h_kilo,h_sigara_durumu,
                                                    h_alkol_durumu,h_aciklama,h_adet_durumu,h_yasayan_cocuk_sayisi,
                                                    h_dusuk_sayisi,h_dogum_sayisi,h_korunma_yontemi,
                                                    veriTabani.seciliHastaBilgisi.kisi_no)
            self.guncellendiSinyaliYeniKadinIzlem.emit()
            self.close()
        else:
            pass


