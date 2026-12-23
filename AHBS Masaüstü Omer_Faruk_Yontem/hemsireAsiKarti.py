from PyQt5 import QtWidgets, uic
from PyQt5.QtCore import Qt

import hemsireAsiEkle
import veriTabani
from veriTabani import seciliHastaBilgisi


class HemsireAsiKarti(QtWidgets.QMainWindow):

    def __init__(self):
        super().__init__()
        # 1. ADIM: Qt Designer'da yaptığın tasarımı yüklüyoruz
        try:
            uic.loadUi('hemsireAsiKarti.ui', self)
        except FileNotFoundError :
            print("Hata : .ui dosyası bulunamadi")

        self.kisiBilgileriDoldur()
        self.hasta_asi_gecmisi()
        self.yeni_asi_butonu.clicked.connect(self.yeni_asi_fonksiyonu)

    def kisiBilgileriDoldur(self):
        self.kisi_tc.setText(veriTabani.seciliHastaBilgisi.tc)
        self.kisi_adi.setText(veriTabani.seciliHastaBilgisi.ad)
        self.kisi_soyadi.setText(veriTabani.seciliHastaBilgisi.soyad)
        self.kisi_cinsiyet.setText(veriTabani.seciliHastaBilgisi.cinsiyet)
        self.kisi_kan.setText(veriTabani.seciliHastaBilgisi.kan_grubu)
        self.kisi_tel.setText(veriTabani.seciliHastaBilgisi.telefon_no)
        self.kisi_dogum_tarihi.setText(veriTabani.seciliHastaBilgisi.dogum_tarihi)
        self.kisi_medeni_hal.setText(veriTabani.seciliHastaBilgisi.medeni_hal)

    def hasta_asi_gecmisi(self):
        liste = veriTabani.vt.hastanın_asi_gecmisi(seciliHastaBilgisi.kisi_no)
        self.tabloyaListele(liste)
        self.asiKontrol(liste)

    def tabloyaListele(self,liste):
        tablo_basliklari = ["Aşı No","Aşı Adı","Tarih","Aşı Yapan Doktor","Aşı Yapan Hemşire"]
        self.tablo_asi.clear()
        self.tablo_asi.setColumnCount(len(tablo_basliklari))
        self.tablo_asi.setHorizontalHeaderLabels(tablo_basliklari)
        self.tablo_asi.setRowCount(len(liste))

        for satirIndex,satirListe in enumerate(liste):
            for sutunIndex,eleman in enumerate(satirListe):
                item = QtWidgets.QTableWidgetItem(str(eleman))
                item.setTextAlignment(Qt.AlignCenter)
                self.tablo_asi.setItem(satirIndex,sutunIndex,item)

    def asiKontrol(self,liste):
        for i in liste:
            asi = i[1].strip()
            if asi == "Verem Aşısı":
                self.verem.setText("+")
            elif asi == "Su Çiceği Aşısı":
                self.su.setText("+")
            elif asi == "Hepatit A Aşısı":
                self.hepatitA.setText("+")
            elif asi == "Hepatit B Aşısı":
                self.hepatitB.setText("+")
            elif asi == "Çocuk Felci Aşısı":
                self.cocuk.setText("+")
            elif asi == "Karma (difteri,boğmaca,tetanoz) Aşısı":
                self.karma.setText("+")
            elif asi == "KKK (Kızamık,Kızamıkcık,Kabakulak) Aşısı":
                self.kkk.setText("+")
            elif asi == "KPA Aşısı":
                self.kpa.setText("+")
            elif asi == "Tetanoz Aşısı":
                self.tetanoz.setText("+")

    #yeni asi ekleme ekranına yönlendirir
    def yeni_asi_fonksiyonu(self):
        self.asi_ekle = hemsireAsiEkle.HemsireAsiEkle()
        self.asi_ekle.guncellendiSinyaliHemsireAsi.connect(self.hasta_asi_gecmisi)
        self.asi_ekle.show()

