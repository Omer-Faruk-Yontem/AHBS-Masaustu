from PyQt5 import QtWidgets, uic
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QBrush, QColor

from PyQt5.QtWidgets import QDesktopWidget, QTableWidgetItem
from datetime import datetime
import veriTabani



class HemsireBebekAsiTakibi(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        # 1. ADIM: Qt Designer'da yaptığın tasarımı yüklüyoruz
        try:
            uic.loadUi('hemsireBebekAsiTakibi.ui', self)
        except FileNotFoundError :
            print("Hata : .ui dosyası bulunamadi")
        self.kisiBilgileriDoldur()
        self.tabloyu_ayarla()
        self.bebek_asi_takibi_fonksiyonu()


    def kisiBilgileriDoldur(self):

        self.kisi_tc.setText(veriTabani.seciliHastaBilgisi.tc)
        self.kisi_adi.setText(veriTabani.seciliHastaBilgisi.ad)
        self.kisi_soyadi.setText(veriTabani.seciliHastaBilgisi.soyad)
        self.kisi_cinsiyet.setText(veriTabani.seciliHastaBilgisi.cinsiyet)
        self.kisi_kan.setText(veriTabani.seciliHastaBilgisi.kan_grubu)
        self.kisi_tel.setText(veriTabani.seciliHastaBilgisi.telefon_no)
        self.kisi_dogum_tarihi.setText(veriTabani.seciliHastaBilgisi.dogum_tarihi)
        self.kisi_medeni_hal.setText(veriTabani.seciliHastaBilgisi.medeni_hal)

    def tabloyu_ayarla(self):
        # İsim "takip_tablosu" olarak düzeltildi
        self.takip_tablosu.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        self.takip_tablosu.verticalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        self.takip_tablosu.setStyleSheet("font-weight: bold; font-size: 16px;")

    from datetime import datetime

    def hastanin_guncel_yasini_hesapla(self, dogum_tarihi_str):
        try:
            # Metin halindeki tarihi Python'un anlayacağı datetime objesine çeviriyoruz
            dogum_tarihi = datetime.strptime(dogum_tarihi_str, "%Y-%m-%d")
            bugun = datetime.now()

            # Yıl farkını 12 ile çarpıp (aya çevirip), üzerine ay farkını ekliyoruz
            ay_yasi = (bugun.year - dogum_tarihi.year) * 12 + bugun.month - dogum_tarihi.month

            return ay_yasi

        except Exception as hata:
            print("Yaş hesaplama hatası:", hata)
            return 0  # Hata durumunda sistemi çökertmemek için 0 döndürür

    from datetime import datetime

    def muayene_ve_dogum_farkini_hesapla(self, muayene_tarihi_str, dogum_tarihi_str):
        try:
            muayene_tarihi = datetime.strptime(muayene_tarihi_str, "%Y-%m-%d")
            dogum_tarihi = datetime.strptime(dogum_tarihi_str, "%Y-%m-%d")

            # İki tarih arasındaki toplam GÜN farkını bulur
            gun_farki = (muayene_tarihi - dogum_tarihi).days

            # İki tarih arasındaki AY farkını bulur
            ay_farki = (muayene_tarihi.year - dogum_tarihi.year) * 12 + muayene_tarihi.month - dogum_tarihi.month

            # İkisini birden döndürüyoruz, ihtiyacın olanı kullanabilirsin
            return ay_farki, gun_farki

        except Exception as hata:
            print("Tarih farkı hesaplama hatası:", hata)
            return 0, 0

    def bebek_asi_takibi_fonksiyonu(self):

        liste = veriTabani.vt.hastanın_asi_gecmisi(veriTabani.seciliHastaBilgisi.kisi_no)
        #hastanın_ay_yasi = self.hastanin_guncel_yasini_hesapla(veriTabani.seciliHastaBilgisi.dogum_tarihi)
        for i in liste:
            ay_farki, gun_farki = self.muayene_ve_dogum_farkini_hesapla(i[2],
                                                                        veriTabani.seciliHastaBilgisi.dogum_tarihi)
            if(gun_farki <= 30):
                if (str(i[1]).strip() == "Hepatit B Aşısı"):
                        self.takip_tablosu.setItem(0, 0,self.hucre_olustur("+") )
                        self.takip_tablosu.viewport().update()

            elif (30 <= gun_farki and gun_farki <= 60):
                if (i[1] == "Verem Aşısı"):
                    self.takip_tablosu.setItem(1, 1, self.hucre_olustur("+"))
                if (i[1] == "KPA Aşısı"):
                    self.takip_tablosu.setItem(2, 1, self.hucre_olustur("+"))
                if (i[1] == "DaBT-İPA-Hib Aşısı"):
                    self.takip_tablosu.setItem(3, 1, self.hucre_olustur("+"))
            elif (60 <= gun_farki and gun_farki <= 120):
                if (i[1] == "KPA Aşısı"):
                    self.takip_tablosu.setItem(2, 2, self.hucre_olustur("+"))
                if (i[1] == "DaBT-İPA-Hib Aşısı"):
                    self.takip_tablosu.setItem(3, 2, self.hucre_olustur("+"))

            elif(120 <= gun_farki and gun_farki <= 180):
                if (i[1] == "Hepatit B Aşısı"):
                    self.takip_tablosu.setItem(0, 3, self.hucre_olustur("+"))
                if (i[1] == "DaBT-İPA-Hib Aşısı"):
                    self.takip_tablosu.setItem(3, 3, self.hucre_olustur("+"))
                if (i[1] == "OPA Aşısı"):
                    self.takip_tablosu.setItem(4, 3, self.hucre_olustur("+"))
            elif (180 <= gun_farki and gun_farki <= 360):
                if (i[1] == "KPA Aşısı"):
                    self.takip_tablosu.setItem(2, 4, self.hucre_olustur("R"))
                if (i[1] == "Su Çiceği Aşısı"):
                    self.takip_tablosu.setItem(5, 4, self.hucre_olustur("+"))
                if (i[1] == "KKK (Kızamık,Kızamıkcık,Kabakulak) Aşısı"):
                    self.takip_tablosu.setItem(6, 4, self.hucre_olustur("+"))

            elif(360 <= gun_farki and gun_farki <= 540):
                if (i[1] == "OPA Aşısı"):
                    self.takip_tablosu.setItem(4, 5, self.hucre_olustur("+"))
                if (i[1] == "DaBT-İPA-Hib Aşısı"):
                    self.takip_tablosu.setItem(3, 5, self.hucre_olustur("R"))
                if (i[1] == "Hepatit A Aşısı"):
                    self.takip_tablosu.setItem(7, 5, self.hucre_olustur("+"))

            elif (540 <= gun_farki and gun_farki <= 720):
                if (i[1] == "Hepatit A Aşısı"):
                    self.takip_tablosu.setItem(7, 6, self.hucre_olustur("+"))
            elif (720 <= gun_farki and gun_farki <= 1440):
                if (i[1] == "KKK (Kızamık,Kızamıkcık,Kabakulak) Aşısı"):
                    self.takip_tablosu.setItem(6, 7, self.hucre_olustur("+"))
                if (i[1] == "DaBT-İPA  Aşısı"):
                    self.takip_tablosu.setItem(8, 7, self.hucre_olustur("R"))

            elif (1440 <= gun_farki and gun_farki <= 4680):
                if (i[1] == "Td Aşısı"):
                    self.takip_tablosu.setItem(9, 8, self.hucre_olustur("R"))


    def hucre_olustur(self, isaret):  # self parametresi eklendi!
        item = QtWidgets.QTableWidgetItem(isaret)
        item.setTextAlignment(Qt.AlignCenter)

        # setStyleSheet YERİNE setForeground ve QBrush kullanıyoruz
        if isaret == "+":
            item.setForeground(QBrush(QColor("green")))
        elif isaret == "R":
            item.setForeground(QBrush(QColor("green")))

        return item