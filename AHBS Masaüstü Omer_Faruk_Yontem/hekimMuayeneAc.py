from datetime import datetime

from PyQt5 import QtWidgets, uic
from PyQt5.QtCore import pyqtSignal
from PyQt5.QtWidgets import QMessageBox, QCompleter

import veriTabani

from PyQt5.QtWidgets import QCompleter
from PyQt5.QtCore import Qt

from PyQt5.QtWidgets import QCompleter
from PyQt5.QtCore import Qt, QSortFilterProxyModel


class HekimMuayeneAc(QtWidgets.QMainWindow):
    guncellendiSinyaliYeniMuayene = pyqtSignal()

    def __init__(self):
        super().__init__()
        # 1. ADIM: Qt Designer'da yaptığın tasarımı yüklüyoruz
        try:
            uic.loadUi('hekimMuayeneAc.ui', self)
        except FileNotFoundError :
            print("Hata : .ui dosyası bulunamadi")

        self.kisiBilgileriDoldur()
        self.kronikHastaliklariGoster()
        self.iptal_butonu.clicked.connect(self.close)
        self.kaydet_butonu.clicked.connect(self.muayeneIsleminiKaydet)

        self.cb_deneme_ilac()


        self.tani_butonu.clicked.connect(self.cb_tani_ekle)
        self.tani_eksi_butonu.clicked.connect(self.son_taniyi_cikar)
        self.ilac_butonu.clicked.connect(self.cb_ilac_ekle)
        self.ilac_eksi_butonu.clicked.connect(self.son_ilaci_cikar)
        self.rapor_butonu.clicked.connect(self.rapor_ekle)
        self.rapor_eksi_butonu.clicked.connect(self.rapor_temizle)
        self.gun_butonu.clicked.connect(self.rapor_suresi_belirle)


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

    def kronikHastaliklariGoster(self):
        liste = veriTabani.vt.kronik_hastalıklar_listesi(veriTabani.seciliHastaBilgisi.kisi_no)
        if liste and len(liste) > 1:
            self.kronik_bilgi.setPlainText(liste[1])
            self.kronik_tarih.setStyleSheet("color: red;")
            self.kronik_tarih.setText(str(liste[2]))
        else:
            self.kronik_bilgi.clear()


    # + butonu ile tanilari textEdit (tanilar) taşır
    def cb_tani_ekle(self):
        secilen_tani = self.cb_tani.currentText().strip()

        # 2. TextEdit'in içindeki mevcut metni al
        mevcut_metin = self.tanilar.toPlainText()

        if secilen_tani in mevcut_metin:
            return

            #taniyi TextEdit'e alt alta fırlat
        self.tanilar.append(secilen_tani)

    def son_taniyi_cikar(self):
        # 1. Kutudaki mevcut tüm yazıyı al ve sağındaki/solundaki gereksiz boşlukları temizle
        mevcut_yazi = self.tanilar.toPlainText().strip()

        # Eğer kutu zaten boşsa hata vermemesi için işlemi anında durdur
        if not mevcut_yazi:
            return

        # 2. Yazıları alt alta eklediğini varsayarak '\n' (enter) karakterinden bölüp listeye çeviriyoruz.
        # NOT: Eğer eklerken "Astım, Diyabet" gibi aralarına virgül koyuyorsan, split('\n') yerine split(', ') kullanmalısın.
        tanilar_listesi = mevcut_yazi.split('\n')

        # 3. Listenin en sonundaki elemanı sil
        if len(tanilar_listesi) > 0:
            tanilar_listesi.pop() # pop() komutu her zaman bir listenin son elemanını havaya uçurur

        # 4. Kalan elemanları tekrar alt alta birleştir ve kutuya tertemiz bir şekilde geri yaz
        yeni_yazi = '\n'.join(tanilar_listesi)
        self.tanilar.setPlainText(yeni_yazi)

    def cb_ilac_ekle(self):
        secilen_ilac = self.cb_ilac.currentText().strip()

        # 2. TextEdit'in içindeki mevcut metni al
        mevcut_metin = self.ilaclar.toPlainText()

        if secilen_ilac in mevcut_metin:
            return

            #taniyi TextEdit'e alt alta fırlat
        self.ilaclar.append(secilen_ilac)

    def son_ilaci_cikar(self):

        mevcut_yazi = self.ilaclar.toPlainText().strip()

        if not mevcut_yazi:
            return

        ilaclar_listesi = mevcut_yazi.split('\n')

        if len(ilaclar_listesi) > 0:
            ilaclar_listesi.pop() # pop() komutu her zaman bir listenin son elemanını havaya uçurur

        yeni_yazi = '\n'.join(ilaclar_listesi)
        self.ilaclar.setPlainText(yeni_yazi)

    def rapor_ekle(self):
        rapor_turu = self.cb_rapor.currentText().strip()
        self.rapor_adi.setText(str(rapor_turu))
        if rapor_turu == "İstirahat Raporu (Tek Hekim)":
            self.cb_gun.setEnabled(True)
            self.rapor_suresi.setText("1 Gün")
        else:
            self.cb_gun.setEnabled(False)
            self.cb_gun.setCurrentIndex(-1)
            self.rapor_suresi.clear()

    def rapor_temizle(self):
        self.rapor_adi.clear()

    def rapor_suresi_belirle(self):
        rapor_sure = self.cb_gun.currentText().strip()
        self.rapor_suresi.setText(str(rapor_sure))
#sikayet,tani,ilac,rapor,rapors
    def muayeneIsleminiKaydet(self):

        soru = QMessageBox.question(self,"Onay Penceresi",
                                    "Bireye bu aşıyı yapmak istediğinize emin misiniz?",
                                    QMessageBox.Yes | QMessageBox.No,
                                    QMessageBox.No)

        if (soru == QMessageBox.Yes):
            veriTabani.vt.muayeneVeriTabaniKaydi(self.tarih.text(), self.doktor_bulgulari.toPlainText(),
                                                 self.hastanin_sikayeti.toPlainText(), self.tanilar.toPlainText(),
                                                 self.ilaclar.toPlainText(), self.rapor_adi.text(),
                                                 self.rapor_suresi.text(),
                                                 veriTabani.seciliHastaBilgisi.kisi_no)
            self.guncellendiSinyaliYeniMuayene.emit()#asik eklendiği zaman hekimAsiKarti (panelinde/sınıfında) tetiklenir
            self.close()
        else:
            pass



    def cb_deneme_ilac(self):
        # ================= İLAÇ ARAMA (İçinde Geçenler) =================
        self.cb_ilac.setEditable(True)
        self.cb_ilac.lineEdit().setPlaceholderText("İlaç ara...")

        ilac_tamamlayici = QCompleter(self)
        ilac_tamamlayici.setCaseSensitivity(Qt.CaseInsensitive)

        # Sadece başlayanları değil, kelimenin içinde geçenleri de listeler
        ilac_tamamlayici.setFilterMode(Qt.MatchContains)

        ilac_tamamlayici.setModel(self.cb_ilac.model())
        self.cb_ilac.setCompleter(ilac_tamamlayici)

        # ================= TANI ARAMA (İçinde Geçenler) =================
        self.cb_tani.setEditable(True)
        self.cb_tani.lineEdit().setPlaceholderText("Tanı ara...")

        tani_tamamlayici = QCompleter(self)
        tani_tamamlayici.setCaseSensitivity(Qt.CaseInsensitive)

        # Sadece başlayanları değil, kelimenin içinde geçenleri de listeler
        tani_tamamlayici.setFilterMode(Qt.MatchContains)

        tani_tamamlayici.setModel(self.cb_tani.model())
        self.cb_tani.setCompleter(tani_tamamlayici)

        # ================= RAPOR ARAMA (İçinde Geçenler) =================
        self.cb_rapor.setEditable(True)
        self.cb_rapor.lineEdit().setPlaceholderText("Rapor ara...")

        rapor_tamamlayici = QCompleter(self)
        rapor_tamamlayici.setCaseSensitivity(Qt.CaseInsensitive)

        # Kelimenin içinde geçenleri de listeler
        rapor_tamamlayici.setFilterMode(Qt.MatchContains)

        rapor_tamamlayici.setModel(self.cb_rapor.model())
        self.cb_rapor.setCompleter(rapor_tamamlayici)

