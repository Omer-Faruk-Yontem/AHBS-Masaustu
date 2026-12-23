from PyQt5 import QtWidgets, uic
from PyQt5.QtCore import Qt, pyqtSignal
from datetime import datetime

from PyQt5.QtWidgets import QMessageBox

import veriTabani


class HemsireYeniCocukIzlem(QtWidgets.QMainWindow):

    guncellendiSinyaliYeniCocukIzlem = pyqtSignal()

    def __init__(self):
        super().__init__()
        # 1. ADIM: Qt Designer'da yaptığın tasarımı yüklüyoruz
        try:
            uic.loadUi('hemsireYeniCocukIzlem.ui', self)
        except FileNotFoundError :
            print("Hata : .ui dosyası bulunamadi")
        self.kisiBilgileriDoldur()

        self.cb_gorme_isitme.currentTextChanged.connect(self.gorme_isitme.setText)
        self.cb_psikomotor.currentTextChanged.connect(self.psikomotor.setText)
        self.cb_istismar.currentTextChanged.connect(self.istismar.setText)

        self.iptal_butonu.clicked.connect(self.close)
        self.kaydet_butonu.clicked.connect(self.cocukIzlemiVeriTabaninaGonder)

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

    def cocukIzlemiVeriTabaninaGonder(self):
        # 1. Metin kutularındaki (QLineEdit) verileri çekiyoruz
        tansiyon = self.tansiyon.text()
        nabiz = self.nabiz.text()
        boy = self.boy.text()
        kilo = self.kilo.text()

        # 2. Açılır kutulardaki (QComboBox) güncel seçimleri çekiyoruz
        gorme_isitme = self.gorme_isitme.text()
        psikomotor = self.psikomotor.text()
        istismar = self.istismar.text()

        # 3. Metin alanı (QTextEdit) ve tarih verisini çekiyoruz
        aciklama = self.aciklama.toPlainText()
        tarih = self.tarih.text()

        # 4. Seçili hastanın ID'si (Bunu kendi sisteminde nerede tutuyorsan ona göre değiştir)
        kisi_no = veriTabani.seciliHastaBilgisi.kisi_no

        # 5. Boş alan kontrolü (Zorunlu alanları kendi insiyatifine göre artırabilirsin)
        if not tansiyon or not nabiz or not boy or not kilo:
            QMessageBox.warning(self, "Uyarı", "Lütfen fiziksel ölçümleri eksiksiz giriniz!")
            return


        # 2. Hemşireye onay soruyoruz
        soru = QMessageBox.question(self, "Onay Penceresi",
                                    "Çocuk İzlem Formunu kaydetmek istiyor musun?",
                                    QMessageBox.Yes | QMessageBox.No,
                                    QMessageBox.No)

        # 3. Evet derse veritabanına gönder ve pencereyi kapat
        if (soru == QMessageBox.Yes):
            # 6. Veritabanına gönderme işlemi
            basari = veriTabani.vt.yeniCocukIzlemEkle(tarih, tansiyon, nabiz, boy, kilo, gorme_isitme, psikomotor,
                                                      istismar, aciklama, kisi_no)

            if basari:
                self.guncellendiSinyaliYeniCocukIzlem.emit()
                QMessageBox.information(self, "Başarılı", "Çocuk izlem kaydı sisteme başarıyla eklendi!")
                self.close()  # Başarılı kayıttan sonra pencereyi otomatik kapat
            else:
                QMessageBox.critical(self, "Hata", "Kayıt sırasında veritabanı hatası oluştu.")
        else:
            pass

