from PyQt5 import QtWidgets, uic
from PyQt5.QtCore import Qt

from PyQt5.QtWidgets import QDesktopWidget

import hemsireYeniGebeIzlem
import veriTabani

class HemsireGebeIzlem(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        # 1. ADIM: Qt Designer'da yaptığın tasarımı yüklüyoruz
        try:
            uic.loadUi('hemsireGebeIzlem.ui', self)
        except FileNotFoundError :
            print("Hata : .ui dosyası bulunamadi")
        self.kisiBilgileriDoldur()
        self.kronikHastaliklariGoster()
        self.gebe_izlem_gecmisi()
        self.gebe_izlem_tablosu.cellClicked.connect(self.tablodan_yukari_aktar)

        self.yeni_gebe_izlem_butonu.clicked.connect(self.yeni_Izlem)

    def kisiBilgileriDoldur(self):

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

    def gebe_izlem_gecmisi(self):
        # Seçili hastanın gebe izlem verilerini veritabanından çekiyoruz
        liste = veriTabani.vt.gebeIzlemleriDon(veriTabani.seciliHastaBilgisi.kisi_no)
        # Eğer geçmiş izlem varsa tabloyu doldur
        if liste:
            self.gebeTabloyaListele(liste)

    def gebeTabloyaListele(self, liste):
        # Gebe izlem tablosunun başlıklarını, veritabanından çektiğimiz sıraya göre ayarlıyoruz
        tablo_basliklari = ["İzlem Tarihi", "Tansiyon", "Nabız", "Ateş", "Kilo",
                            "Kanama Durumu", "Ağrı Durumu", "Ödem Durumu",
                            "Çocuk Kalp Sesi", "Demir Vitamini", "Açıklama"]

        self.gebe_izlem_tablosu.clear()
        self.gebe_izlem_tablosu.setColumnCount(len(tablo_basliklari))
        self.gebe_izlem_tablosu.setHorizontalHeaderLabels(tablo_basliklari)
        self.gebe_izlem_tablosu.setRowCount(len(liste))

        for satirIndex, satirListe in enumerate(liste):
            for sutunIndex, eleman in enumerate(satirListe):
                # Ekranda "None" yazısı görünmemesi için güvenlik kalkanı
                yazi = str(eleman) if eleman is not None else ""

                item = QtWidgets.QTableWidgetItem(yazi)
                item.setTextAlignment(Qt.AlignCenter)  # Yazıları hücrenin tam ortasına hizala
                self.gebe_izlem_tablosu.setItem(satirIndex, sutunIndex, item)

    def tablodan_yukari_aktar(self, satir, sutun):
        # 1. Sütunlardan verileri hücre hücre çekiyoruz (Gebe Tablosu Sıralamasına Göre)
        tarih = self.gebe_izlem_tablosu.item(satir, 0).text() if self.gebe_izlem_tablosu.item(satir, 0) else ""
        tansiyon = self.gebe_izlem_tablosu.item(satir, 1).text() if self.gebe_izlem_tablosu.item(satir, 1) else ""
        nabiz = self.gebe_izlem_tablosu.item(satir, 2).text() if self.gebe_izlem_tablosu.item(satir, 2) else ""
        ates = self.gebe_izlem_tablosu.item(satir, 3).text() if self.gebe_izlem_tablosu.item(satir, 3) else ""
        kilo = self.gebe_izlem_tablosu.item(satir, 4).text() if self.gebe_izlem_tablosu.item(satir, 4) else ""
        kanama_durumu = self.gebe_izlem_tablosu.item(satir, 5).text() if self.gebe_izlem_tablosu.item(satir, 5) else ""
        agri_durumu = self.gebe_izlem_tablosu.item(satir, 6).text() if self.gebe_izlem_tablosu.item(satir, 6) else ""
        odem_durumu = self.gebe_izlem_tablosu.item(satir, 7).text() if self.gebe_izlem_tablosu.item(satir, 7) else ""
        cocuk_kalp_sesi = self.gebe_izlem_tablosu.item(satir, 8).text() if self.gebe_izlem_tablosu.item(satir,
                                                                                                        8) else ""
        demir_vitamini = self.gebe_izlem_tablosu.item(satir, 9).text() if self.gebe_izlem_tablosu.item(satir, 9) else ""
        aciklama = self.gebe_izlem_tablosu.item(satir, 10).text() if self.gebe_izlem_tablosu.item(satir, 10) else ""

        # 2. Çektiğimiz verileri doğrudan arayüzdeki (UI) kutulara basıyoruz
        self.tarih.setText(tarih)
        self.tansiyon.setText(tansiyon)
        self.nabiz.setText(nabiz)
        self.ates.setText(ates)
        self.kilo.setText(kilo)
        self.kanama_durumu.setText(kanama_durumu)
        self.agri_durumu.setText(agri_durumu)
        self.odem_durumu.setText(odem_durumu)
        self.cocuk_kalp_sesi.setText(cocuk_kalp_sesi)

        # .ui dosyasındaki isimlendirmeye (demir_vitamani) sadık kalıyoruz
        self.demir_vitamani.setText(demir_vitamini)

        # Açıklama büyük metin kutusu (QTextEdit) olduğu için setPlainText ile aktarılıyor
        self.aciklama.setPlainText(aciklama)

    def yeni_Izlem(self):
        self.gebeIzlemPaneli = hemsireYeniGebeIzlem.HemsireYeniGebeIzlem()

        # --- PENCEREYİ EKRANIN ORTASINA ALMA KODLARI ---
        pencere_geometrisi = self.gebeIzlemPaneli.frameGeometry()  # Pencerenin boyutlarını al
        ekran_merkezi = QDesktopWidget().availableGeometry().center()  # Monitörün tam merkez noktasını bul
        pencere_geometrisi.moveCenter(ekran_merkezi)  # Pencerenin merkezini, monitörün merkezine taşı
        self.gebeIzlemPaneli.move(pencere_geometrisi.topLeft())  # Pencereyi yeni koordinatına oturt
        # ----------------------------------------------
        self.gebeIzlemPaneli.guncellendiSinyaliYeniGebeIzlem.connect(self.gebe_izlem_gecmisi)
        self.gebeIzlemPaneli.show()