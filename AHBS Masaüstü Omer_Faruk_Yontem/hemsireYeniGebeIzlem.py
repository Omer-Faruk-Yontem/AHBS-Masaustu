from PyQt5 import QtWidgets, uic
from PyQt5.QtCore import Qt, pyqtSignal
from datetime import datetime

from PyQt5.QtWidgets import QMessageBox

import veriTabani


class HemsireYeniGebeIzlem(QtWidgets.QMainWindow):

    guncellendiSinyaliYeniGebeIzlem = pyqtSignal()

    def __init__(self):
        super().__init__()

        # 1. ADIM: Qt Designer'da yaptığın tasarımı yüklüyoruz
        try:
            uic.loadUi('hemsireYeniGebeIzlem.ui', self)
        except FileNotFoundError :
            print("Hata : .ui dosyası bulunamadi")
        self.kisiBilgileriDoldur()
        self.cb_kanama_durumu.currentTextChanged.connect(self.kanama_durumu.setText)
        self.cb_agri_durumu.currentTextChanged.connect(self.agri_durumu.setText)
        self.cb_odem_durumu.currentTextChanged.connect(self.odem_durumu.setText)
        self.cb_cocuk_kalp_sesi.currentTextChanged.connect(self.cocuk_kalp_sesi.setText)
        self.cb_demir_vitamini.currentTextChanged.connect(self.demir_vitamini.setText)
        self.iptal_butonu.clicked.connect(self.close)
        self.kaydet_butonu.clicked.connect(self.gebeIzlemiVeriTabaniaGonder)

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

    def gebeIzlemiVeriTabaniaGonder(self):
        y_tarih = self.tarih.text().strip()
        y_tansiyon = self.tansiyon.text().strip()
        y_nabiz = self.nabiz.text().strip()
        y_ates = self.ates.text().strip()
        y_kilo = self.kilo.text().strip()
        y_kanama_durumu = self.kanama_durumu.text().strip()
        y_agri_durumu = self.agri_durumu.text().strip()
        y_odem_durumu = self.odem_durumu.text().strip()
        y_cocuk_kalp_sesi = self.cocuk_kalp_sesi.text().strip()
        y_demir_vitamini = self.demir_vitamini.text().strip()
        y_aciklama = self.aciklama.toPlainText().strip()
        y_kisi_no = veriTabani.seciliHastaBilgisi.kisi_no
        y_hemsire_no = veriTabani.hemsire.hemsire_no

        soru = QMessageBox.question(self, "Onay Penceresi",
                                    "Gebe İzlem Formunu kaydetmek istiyor musun?",
                                    QMessageBox.Yes | QMessageBox.No,
                                    QMessageBox.No)

        if (soru == QMessageBox.Yes):

            basari = veriTabani.vt.yeniGebeIzlemEkle(y_tarih,y_tansiyon,y_nabiz,y_ates,y_kilo,y_kanama_durumu,
                                                     y_agri_durumu,y_odem_durumu,y_cocuk_kalp_sesi,y_demir_vitamini,
                                                     y_aciklama,y_kisi_no,y_hemsire_no)

            if basari:
                self.guncellendiSinyaliYeniGebeIzlem.emit()
                QMessageBox.information(self, "Başarılı", "Gebe izlem kaydı başarıyla eklendi!")
                self.close()
            else:
                QMessageBox.critical(self, "Hata", "Kayıt sırasında veritabanı hatası oluştu.")


        else:
            pass


