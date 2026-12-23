from PyQt5 import QtWidgets, uic
from PyQt5.QtCore import Qt, pyqtSignal
from datetime import datetime

from PyQt5.QtWidgets import QMessageBox

import veriTabani


class HemsireYeniLohusaIzlem(QtWidgets.QMainWindow):

    guncellendiSinyaliYeniLohusaIzlem = pyqtSignal()

    def __init__(self):
        super().__init__()
        # 1. ADIM: Qt Designer'da yaptığın tasarımı yüklüyoruz
        try:
            uic.loadUi('hemsireYeniLohusaIzlem.ui', self)
        except FileNotFoundError :
            print("Hata : .ui dosyası bulunamadi")
        self.kisiBilgileriDoldur()

        self.cb_kanama_durumu.currentTextChanged.connect(self.kanama_durumu.setText)
        self.cb_kan_uyusmazligi.currentTextChanged.connect(self.kan_uyusmazligi.setText)
        self.cb_psikolojik_durum.currentTextChanged.connect(self.psikolojik_durum.setText)
        self.cb_emzirme_durumu.currentTextChanged.connect(self.emzirme_durumu.setText)
        self.cb_istismar_durumu.currentTextChanged.connect(self.istismar_durumu.setText)
        self.iptal_butonu.clicked.connect(self.close)
        self.kaydet_butonu.clicked.connect(self.lohusaIzlemiVeriTabaninaGonder)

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


    def lohusaIzlemiVeriTabaninaGonder(self):
        # 1. Metin kutularından (QLineEdit) verileri çekiyoruz
        # Bu kutular ComboBox'lardan gelen verileri zaten otomatik alıyor
        tarih = self.tarih.text()
        tansiyon = self.tansiyon.text()
        nabiz = self.nabiz.text()
        ates = self.ates.text()
        kan_uyusmazligi = self.kan_uyusmazligi.text()
        kanama_durumu = self.kanama_durumu.text()
        psikolojik = self.psikolojik_durum.text()
        emzirme = self.emzirme_durumu.text()
        istismar = self.istismar_durumu.text()

        # 2. Metin alanı (QTextEdit)
        aciklama = self.aciklama.toPlainText()

        # 3. Hastanın ID'si ve Hemşire ID'si
        kisi_no = veriTabani.seciliHastaBilgisi.kisi_no
        hemsire_no = veriTabani.hemsire.hemsire_no

        # 4. Zorunlu alan kontrolü (Fiziksel ölçümler)
        if not tansiyon or not nabiz or not ates:
            QMessageBox.warning(self, "Uyarı", "Lütfen fiziksel ölçümleri (Tansiyon, Nabız, Ateş) eksiksiz giriniz!")
            return

        # 2. Hemşireye onay soruyoruz
        soru = QMessageBox.question(self, "Onay Penceresi",
                                    "Lohusa İzlem Formunu kaydetmek istiyor musun?",
                                    QMessageBox.Yes | QMessageBox.No,
                                    QMessageBox.No)

        # 3. Evet derse veritabanına gönder ve pencereyi kapat
        if (soru == QMessageBox.Yes):
            # 5. Veritabanına gönderme işlemi
            # Not: veriTabani.py içerisindeki yeniLohusaIzlemEkle fonksiyonunun
            # bu 12 parametreyi kabul ettiğinden emin ol.
            basari = veriTabani.vt.yeniLohusaIzlemEkle(
                tarih, tansiyon, nabiz, ates, kan_uyusmazligi,
                kanama_durumu, psikolojik, emzirme, istismar,
                aciklama, kisi_no, hemsire_no
            )

            if basari:
                # Eğer ana ekrana sinyal göndermek istersen burayı açabilirsin
                self.guncellendiSinyaliYeniLohusaIzlem.emit()
                QMessageBox.information(self, "Başarılı", "Lohusa izlem kaydı başarıyla eklendi!")
                self.close()
            else:
                QMessageBox.critical(self, "Hata", "Kayıt sırasında veritabanı hatası oluştu.")
        else:
            pass


