from PyQt5 import QtWidgets, uic
from PyQt5.QtCore import Qt
from datetime import datetime

from PyQt5.QtWidgets import QDesktopWidget

import hemsireYeniKadinIzlem
import veriTabani


class HemsireKadinIzlem(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        # 1. ADIM: Qt Designer'da yaptığın tasarımı yüklüyoruz
        try:
            uic.loadUi('hemsireKadinIzlem.ui', self)
        except FileNotFoundError :
            print("Hata : .ui dosyası bulunamadi")
        self.kisiBilgileriDoldur()
        self.kadin_izlem_gecmisi()
        self.kadin_izlem_tablosu.cellClicked.connect(self.tablodan_yukari_aktar)

        self.yeni_kadin_izlem_butonu.clicked.connect(self.yeni_Izlem)

    def kisiBilgileriDoldur(self):

        self.kisi_tc.setText(veriTabani.seciliHastaBilgisi.tc)
        self.kisi_adi.setText(veriTabani.seciliHastaBilgisi.ad)
        self.kisi_soyadi.setText(veriTabani.seciliHastaBilgisi.soyad)
        self.kisi_cinsiyet.setText(veriTabani.seciliHastaBilgisi.cinsiyet)
        self.kisi_kan.setText(veriTabani.seciliHastaBilgisi.kan_grubu)
        self.kisi_tel.setText(veriTabani.seciliHastaBilgisi.telefon_no)
        self.kisi_dogum_tarihi.setText(veriTabani.seciliHastaBilgisi.dogum_tarihi)
        self.kisi_medeni_hal.setText(veriTabani.seciliHastaBilgisi.medeni_hal)

    def kadin_izlem_gecmisi(self):
        liste = veriTabani.vt.KadinIzlemBilgileri(veriTabani.seciliHastaBilgisi.kisi_no)
        self.tabloyaListele(liste)

    def tabloyaListele(self,liste):
        tablo_basliklari = ["İzlem Tarihi","Tansiyon","Nabız","Boy(cm)","Kilo(Kg)","Sigara Durumu",
                            "Alkol Durumu","Hemşire Açıklaması","Adet Durumu","Yaşayan Çocuk Sayısı",
                            "Düşük Sayısı","Doğum Sayısı","Korunma Yöntemi"]
        self.kadin_izlem_tablosu.clear()
        self.kadin_izlem_tablosu.setColumnCount(len(tablo_basliklari))
        self.kadin_izlem_tablosu.setHorizontalHeaderLabels(tablo_basliklari)
        self.kadin_izlem_tablosu.setRowCount(len(liste))

        for satirIndex,satirListe in enumerate(liste):
            for sutunIndex,eleman in enumerate(satirListe):
                item = QtWidgets.QTableWidgetItem(str(eleman))
                item.setTextAlignment(Qt.AlignCenter)
                self.kadin_izlem_tablosu.setItem(satirIndex,sutunIndex,item)


    def tablodan_yukari_aktar(self, satir, sutun):
        # 1. Tıklanan satırdaki hücreleri çekiyoruz.
        tarih = self.kadin_izlem_tablosu.item(satir, 0).text() if self.kadin_izlem_tablosu.item(satir, 0) else ""
        tansiyon = self.kadin_izlem_tablosu.item(satir, 1).text() if self.kadin_izlem_tablosu.item(satir, 1) else ""
        nabiz = self.kadin_izlem_tablosu.item(satir, 2).text() if self.kadin_izlem_tablosu.item(satir, 2) else ""
        boy = self.kadin_izlem_tablosu.item(satir, 3).text() if self.kadin_izlem_tablosu.item(satir, 3) else ""
        kilo = self.kadin_izlem_tablosu.item(satir, 4).text() if self.kadin_izlem_tablosu.item(satir, 4) else ""
        sigara = self.kadin_izlem_tablosu.item(satir, 5).text() if self.kadin_izlem_tablosu.item(satir, 5) else ""
        alkol = self.kadin_izlem_tablosu.item(satir, 6).text() if self.kadin_izlem_tablosu.item(satir, 6) else ""
        aciklama = self.kadin_izlem_tablosu.item(satir, 7).text() if self.kadin_izlem_tablosu.item(satir, 7) else ""

        # --- YENİ EKLENEN KISIM ---
        adet_durumu = self.kadin_izlem_tablosu.item(satir, 8).text() if self.kadin_izlem_tablosu.item(satir, 8) else ""

        yasayan_cocuk = self.kadin_izlem_tablosu.item(satir, 9).text() if self.kadin_izlem_tablosu.item(satir,
                                                                                                        9) else ""
        dusuk = self.kadin_izlem_tablosu.item(satir, 10).text() if self.kadin_izlem_tablosu.item(satir, 10) else ""
        dogum = self.kadin_izlem_tablosu.item(satir, 11).text() if self.kadin_izlem_tablosu.item(satir, 11) else ""
        korunma = self.kadin_izlem_tablosu.item(satir, 12).text() if self.kadin_izlem_tablosu.item(satir, 12) else ""

        # 2. Çektiğimiz verileri kutulara basıyoruz.
        self.tarih.setText(tarih)
        self.tanisyon.setText(tansiyon)
        self.nabiz.setText(nabiz)
        self.boy.setText(boy)
        self.kilo.setText(kilo)
        self.sigara.setText(sigara)
        self.alkol.setText(alkol)

        # --- YENİ EKLENEN KUTU ---
        self.adet.setText(adet_durumu)

        self.yasayan_cocuk.setText(yasayan_cocuk)
        self.dusuk_sayisi.setText(dusuk)
        self.dogum_sayisi.setText(dogum)
        self.korunma.setText(korunma)
        self.aciklama.setPlainText(aciklama)

    def yeni_Izlem(self):
        self.kadinIzlemPaneli = hemsireYeniKadinIzlem.HemsireYeniKadinIzlem()

        # --- PENCEREYİ EKRANIN ORTASINA ALMA KODLARI ---
        pencere_geometrisi = self.kadinIzlemPaneli.frameGeometry()  # Pencerenin boyutlarını al
        ekran_merkezi = QDesktopWidget().availableGeometry().center()  # Monitörün tam merkez noktasını bul
        pencere_geometrisi.moveCenter(ekran_merkezi)  # Pencerenin merkezini, monitörün merkezine taşı
        self.kadinIzlemPaneli.move(pencere_geometrisi.topLeft())  # Pencereyi yeni koordinatına oturt
        # ----------------------------------------------

        self.kadinIzlemPaneli.guncellendiSinyaliYeniKadinIzlem.connect(self.kadin_izlem_gecmisi)
        self.kadinIzlemPaneli.show()