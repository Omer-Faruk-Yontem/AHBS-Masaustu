from PyQt5 import QtWidgets, uic
from PyQt5.QtCore import Qt, pyqtSignal
from datetime import datetime

from PyQt5.QtWidgets import QMessageBox

import veriTabani


class HemsireYeniBebekIzlem(QtWidgets.QMainWindow):

    guncellendiSinyaliYeniBebekIzlem = pyqtSignal()

    def __init__(self):
        super().__init__()
        # 1. ADIM: Qt Designer'da yaptığın tasarımı yüklüyoruz
        try:
            uic.loadUi('hemsireYeniBebekIzlem.ui', self)
        except FileNotFoundError :
            print("Hata : .ui dosyası bulunamadi")
        self.kisiBilgileriDoldur()
        self.cb_on_fontanel.currentTextChanged.connect(self.on_fontanel.setText)
        self.cb_arka_fontanel.currentTextChanged.connect(self.arka_fontanel.setText)
        self.cb_beslenme.currentTextChanged.connect(self.beslenme.setText)

        self.iptal_butonu.clicked.connect(self.close)
        self.kaydet_butonu.clicked.connect(self.bebekIzlemiVeriTabaninaGonder)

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

    def bebekIzlemiVeriTabaninaGonder(self):
        # 1. Arayüzdeki kutulardan verileri çekiyoruz
        b_izlem_tarihi = self.tarih.text()
        b_nabiz = self.nabiz.text()
        b_boy = self.boy.text()
        b_kilo = self.kilo.text()
        b_kafa_capi = self.kafa_capi.text()

        # ComboBox (Açılır Kutu) olanlardan veriyi .currentText() ile alıyoruz
        b_on_fontanel = self.on_fontanel.text()
        b_arka_fontanel = self.arka_fontanel.text()
        b_beslenme = self.beslenme.text()  # Kutunun adı beslenme_durumu ise self.beslenme_durumu yapmalısın

        # Açıklama metin alanı olduğu için .toPlainText() kullanıyoruz
        b_aciklama = self.aciklama.toPlainText()

        # 2. Hemşireye onay soruyoruz
        soru = QMessageBox.question(self, "Onay Penceresi",
                                    "Bebek İzlem Formunu kaydetmek istiyor musun?",
                                    QMessageBox.Yes | QMessageBox.No,
                                    QMessageBox.No)

        # 3. Evet derse veritabanına gönder ve pencereyi kapat
        if (soru == QMessageBox.Yes):
            veriTabani.vt.bebekIzlemVeriTabaniKaydi(
                b_izlem_tarihi, b_nabiz, b_boy, b_kilo, b_kafa_capi,
                b_on_fontanel, b_arka_fontanel, b_beslenme, b_aciklama,
                veriTabani.seciliHastaBilgisi.kisi_no
            )
            QMessageBox.information(self, "Başarılı", "Bebek izlem kaydı sisteme başarıyla eklendi!")
            # Ana ekrandaki tabloyu yenilemek için sinyal ateşliyoruz
            self.guncellendiSinyaliYeniBebekIzlem.emit()
            self.close()
        else:
            pass