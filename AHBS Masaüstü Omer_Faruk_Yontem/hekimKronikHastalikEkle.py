from PyQt5 import QtWidgets, uic
from PyQt5.QtCore import pyqtSignal
from PyQt5.QtWidgets import QMessageBox
from datetime import datetime
import veriTabani

from PyQt5.QtWidgets import QCompleter
from PyQt5.QtCore import Qt, QSortFilterProxyModel


class HekimKronikHastalikEkle(QtWidgets.QMainWindow):
    guncellendiSinyaliKronik = pyqtSignal()

    def __init__(self):
        super().__init__()
        # 1. ADIM: Qt Designer'da yaptığın tasarımı yüklüyoruz
        try:
            uic.loadUi('hekimKronikHastalikEkle.ui', self)
        except FileNotFoundError :
            print("Hata : .ui dosyası bulunamadi")
        self.kisiBilgileriDoldur()
        self.textEditeVeriTabanındanBilgiCek()
        self.cb_kronik_hastaliklar_ara()
        self.hastalikEkleButonu.clicked.connect(self.textEditeEkle)
        self.iptal_butonu.clicked.connect(self.close)
        self.kaydet_butonu.clicked.connect(self.kronikHastalikEkleFonksiyonu)


    def kisiBilgileriDoldur(self):
        self.tarih.setText(datetime.now().strftime("%Y-%m-%d"))

        self.tarih.setText(datetime.now().strftime("%Y-%m-%d"))
        self.kisi_tc.setText(veriTabani.seciliHastaBilgisi.tc)
        self.kisi_adi.setText(veriTabani.seciliHastaBilgisi.ad)
        self.kisi_soyadi.setText(veriTabani.seciliHastaBilgisi.soyad)
        self.kisi_cinsiyet.setText(veriTabani.seciliHastaBilgisi.cinsiyet)
        self.kisi_kan.setText(veriTabani.seciliHastaBilgisi.kan_grubu)
        self.kisi_tel.setText(veriTabani.seciliHastaBilgisi.telefon_no)
        self.kisi_dogum_tarihi.setText(veriTabani.seciliHastaBilgisi.dogum_tarihi)
        self.kisi_medeni_hal.setText(veriTabani.seciliHastaBilgisi.medeni_hal)

    def textEditeVeriTabanındanBilgiCek(self):
        liste = veriTabani.vt.kronik_hastalıklar_listesi(veriTabani.seciliHastaBilgisi.kisi_no)
        if liste and len(liste) > 1:
            self.hastaliklar_textEdit.setPlainText(liste[1])
        else:
            self.hastaliklar_textEdit.clear()

    # + butonu ile hastalıkları textEdit (hastaliklar_textEdit) taşır
    def textEditeEkle(self):
        secilen_hastalik = self.cb_hastaliklar.currentText().strip()

        # 2. TextEdit'in içindeki mevcut metni al
        mevcut_metin = self.hastaliklar_textEdit.toPlainText()

        if secilen_hastalik in mevcut_metin:
            return

            # 4. Hastalığı TextEdit'e alt alta fırlat
        self.hastaliklar_textEdit.append(secilen_hastalik)

    def kronikHastalikEkleFonksiyonu(self):

        soru = QMessageBox.question(self,"Onay Penceresi",
                                    "Kronik Hastalık Bilgileri güncellensin mi?",
                                    QMessageBox.Yes | QMessageBox.No,
                                    QMessageBox.No)

        if (soru == QMessageBox.Yes):

            tum_yazilar = self.hastaliklar_textEdit.toPlainText()

            hastalik_listesi = [h.strip() for h in tum_yazilar.split('\n') if h.strip()]

            tarih = self.tarih.text()

            hasta_id = veriTabani.seciliHastaBilgisi.kisi_no

            veriTabani.vt.kronik_hastalik_ekle(hastalik_listesi,tarih,hasta_id)
            self.guncellendiSinyaliKronik.emit()
            self.close()
        else:
            pass

    def cb_kronik_hastaliklar_ara(self):
        # ================= HASTALIK ARAMA (İçinde Geçenler) =================
        self.cb_hastaliklar.setEditable(True)
        self.cb_hastaliklar.lineEdit().setPlaceholderText("Hastalık ara...")

        hastalik_tamamlayici = QCompleter(self)
        hastalik_tamamlayici.setCaseSensitivity(Qt.CaseInsensitive)

        # Sadece başlayanları değil, kelimenin içinde geçenleri de listeler
        hastalik_tamamlayici.setFilterMode(Qt.MatchContains)

        hastalik_tamamlayici.setModel(self.cb_hastaliklar.model())
        self.cb_hastaliklar.setCompleter(hastalik_tamamlayici)