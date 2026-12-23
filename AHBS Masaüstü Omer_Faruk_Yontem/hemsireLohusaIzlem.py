from PyQt5 import QtWidgets, uic
from PyQt5.QtCore import Qt

from PyQt5.QtWidgets import QDesktopWidget

import hemsireYeniLohusaIzlem
import veriTabani

class HemsireLohusaIzlem(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        # 1. ADIM: Qt Designer'da yaptığın tasarımı yüklüyoruz
        try:
            uic.loadUi('hemsireLohusaIzlem.ui', self)
        except FileNotFoundError :
            print("Hata : .ui dosyası bulunamadi")
        self.kisiBilgileriDoldur()
        self.kronikHastaliklariGoster()
        self.lohusa_izlem_gecmisi()
        self.lohusa_izlem_tablosu.cellClicked.connect(self.tablodan_yukari_aktar)

        self.yeni_lohusa_izlem_butonu.clicked.connect(self.yeni_Izlem)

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

    def lohusa_izlem_gecmisi(self):
        # Seçili hastanın lohusa izlem verilerini veritabanından çekiyoruz
        # Not: veriTabani.py içinde lohusaIzlemleriDon adlı bir fonksiyon oluşturduğundan emin ol.
        liste = veriTabani.vt.lohusaIzlemleriDon(veriTabani.seciliHastaBilgisi.kisi_no)
        self.lohusaTabloyaListele(liste)

    def lohusaTabloyaListele(self, liste):
        # Lohusa izlem tablosunun başlıklarını SQL tablomuzdaki ve tablodan_asagi_aktar fonksiyonundaki sıraya göre ayarlıyoruz
        tablo_basliklari = ["İzlem Tarihi", "Tansiyon", "Nabız", "Ateş", "Kan Uyuşmazlığı",
                            "Kanama Durumu", "Psikolojik Durum", "Emzirme Durumu",
                            "İstismar Durumu", "Açıklama"]

        self.lohusa_izlem_tablosu.clear()
        self.lohusa_izlem_tablosu.setColumnCount(len(tablo_basliklari))
        self.lohusa_izlem_tablosu.setHorizontalHeaderLabels(tablo_basliklari)
        self.lohusa_izlem_tablosu.setRowCount(len(liste))

        for satirIndex, satirListe in enumerate(liste):
            for sutunIndex, eleman in enumerate(satirListe):
                # Ekranda "None" yazısı görünmemesi için ufak bir güvenlik kalkanı
                yazi = str(eleman) if eleman is not None else ""

                item = QtWidgets.QTableWidgetItem(yazi)
                item.setTextAlignment(Qt.AlignCenter)  # Yazıları hücrenin tam ortasına hizala
                self.lohusa_izlem_tablosu.setItem(satirIndex, sutunIndex, item)

    def tablodan_yukari_aktar(self, satir, sutun):
        # 1. Sütunlardan verileri hücre hücre çekiyoruz (Lohusa Tablosuna Göre)
        tarih = self.lohusa_izlem_tablosu.item(satir, 0).text() if self.lohusa_izlem_tablosu.item(satir, 0) else ""
        tansiyon = self.lohusa_izlem_tablosu.item(satir, 1).text() if self.lohusa_izlem_tablosu.item(satir, 1) else ""
        nabiz = self.lohusa_izlem_tablosu.item(satir, 2).text() if self.lohusa_izlem_tablosu.item(satir, 2) else ""
        ates = self.lohusa_izlem_tablosu.item(satir, 3).text() if self.lohusa_izlem_tablosu.item(satir, 3) else ""
        kan_uyusmazligi = self.lohusa_izlem_tablosu.item(satir, 4).text() if self.lohusa_izlem_tablosu.item(satir,
                                                                                                            4) else ""
        kanama_durumu = self.lohusa_izlem_tablosu.item(satir, 5).text() if self.lohusa_izlem_tablosu.item(satir,
                                                                                                          5) else ""
        psikolojik_durum = self.lohusa_izlem_tablosu.item(satir, 6).text() if self.lohusa_izlem_tablosu.item(satir,
                                                                                                             6) else ""
        emzirme_durumu = self.lohusa_izlem_tablosu.item(satir, 7).text() if self.lohusa_izlem_tablosu.item(satir,
                                                                                                           7) else ""
        istismar = self.lohusa_izlem_tablosu.item(satir, 8).text() if self.lohusa_izlem_tablosu.item(satir, 8) else ""
        aciklama = self.lohusa_izlem_tablosu.item(satir, 9).text() if self.lohusa_izlem_tablosu.item(satir, 9) else ""

        # 2. Çektiğimiz verileri doğrudan arayüzdeki (UI) kutulara basıyoruz
        self.tarih.setText(tarih)
        self.tansiyon.setText(tansiyon)
        self.nabiz.setText(nabiz)
        self.ates.setText(ates)
        self.kan_uyusmazligi.setText(kan_uyusmazligi)
        self.kanama_durumu.setText(kanama_durumu)
        self.psikolojik_durum.setText(psikolojik_durum)
        self.emzirme_durumu.setText(emzirme_durumu)
        self.lohusa_istismar_durumu.setText(istismar)

        # Açıklama büyük metin kutusu (QTextEdit) olduğu için setPlainText ile aktarılıyor
        self.aciklama.setPlainText(aciklama)

    def yeni_Izlem(self):
        self.lohusaIzlemPaneli = hemsireYeniLohusaIzlem.HemsireYeniLohusaIzlem()

        # --- PENCEREYİ EKRANIN ORTASINA ALMA KODLARI ---
        pencere_geometrisi = self.lohusaIzlemPaneli.frameGeometry()  # Pencerenin boyutlarını al
        ekran_merkezi = QDesktopWidget().availableGeometry().center()  # Monitörün tam merkez noktasını bul
        pencere_geometrisi.moveCenter(ekran_merkezi)  # Pencerenin merkezini, monitörün merkezine taşı
        self.lohusaIzlemPaneli.move(pencere_geometrisi.topLeft())  # Pencereyi yeni koordinatına oturt
        # ----------------------------------------------
        self.lohusaIzlemPaneli.guncellendiSinyaliYeniLohusaIzlem.connect(self.lohusa_izlem_gecmisi)
        self.lohusaIzlemPaneli.show()