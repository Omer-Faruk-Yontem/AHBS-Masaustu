import sys
from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QApplication, QDesktopWidget

import etfKarti
import etfKartiHemsire
import girisEkrani
import hekimMuayeneEkrani
import hemsireAsiKarti
import hemsireBebekAsiTakibi
import hemsireBebekIzlem
import hemsireCocukIzlem
import hemsireGebeIzlem
import hemsireKadinIzlem
import hemsireLohusaIzlem
import hemsireMuayeneEkrani
import kisiKarti
import kisiKartiHemsire
import veriTabani
from kisiKarti import KisiKarti
from veriTabani import aileHekimi, hastaBilgisi, hemsire
from PyQt5.QtCore import Qt
from datetime import datetime

# Kendi pencere sınıfımızı oluşturuyoruz
class AnaEkranHemsire(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()


        self.sorguButon_inner = ""
        self.sorguButon_and = ""
        # 1. ADIM: Qt Designer'da yaptığın tasarımı yüklüyoruz
        try:
            uic.loadUi('anaEkranHemsire.ui', self)
        except FileNotFoundError :
            print("Hata : .ui dosyası bulunamadi")

        self.hemsireAdi_lineEdit.setText(hemsire.hemsireAdi+" "+hemsire.hemsireSoyadi)
        veriTabani.vt.anaEkran_tümHastalariListele(self)

        self.izlem_butonlarini_gizle()
        # kişileri kriterlere göre listeleme butonları
        self.kisi_listele_butonu.clicked.connect(self.kisi_listele)
        self.erkek_listele_butonu.clicked.connect(self.erkek_Listele)
        self.kadin_listele_butonu.clicked.connect(self.kadin_listele) #
        self.bebek_listele_butonu.clicked.connect(self.bebek_listele)
        self.cocuk_listele_butonu.clicked.connect(self.cocuk_listele)
        self.lohusa_listele_butonu.clicked.connect(self.lohusa_listele)
        self.gebe_listele_butonu.clicked.connect(self.gebe_listele)
        self.altmisBesUstu_listele_butonu.clicked.connect(self.altmisBesUstu_listele)

        #self.lohusa_listele_butonu.clicked.connect(self.deneme)

        self.kisi_karti_butonu.clicked.connect(self.kisi_karti_fonksiyonu)
        self.etf_kisi_karti_butonu.clicked.connect(self.etf_kisi_karti_fonksiyonu)
        self.asi_karti_butonu.clicked.connect(self.asi_karti_fonkisyonu)
        self.muayene_ac_butonu.clicked.connect(self.muayene_ac_fonksiyonu)
        self.oturum_butonu.clicked.connect(self.girisEkraninaDonFonksiyonu)

        # Arama ve Tablo İşlemleri
        self.ara_buton.clicked.connect(self.arama_butonu)
        self.temizle_buton.clicked.connect(self.temizle_butonu)
        self.table.cellClicked.connect(self.kisi_bilgilerini_yukarida_goster)

        #İzlemler Butonu
        self.kadin_izlem_butonu.clicked.connect(self.kadin_izlem_fonksiyonu)
        self.bebek_izlem_butonu.clicked.connect(self.bebek_izlem_fonksiyonu)
        self.cocuk_izlem_butonu.clicked.connect(self.cocuk_izlem_fonksiyonu)
        self.lohusa_izlem_butonu.clicked.connect(self.lohusa_izlem_fonksiyonu)
        self.gebe_izlem_butonu.clicked.connect(self.gebe_izlem_fonksiyonu)

        self.bebek_asi_takibi_butonu.clicked.connect(self.bebek_asi_takibi_fonksiyonu)
        self.cocuk_asi_takibi_butonu.clicked.connect(self.bebek_asi_takibi_fonksiyonu)

    # Listeden seçtiğin hastanın bilgileri yukarıda gözükür
    def kisi_bilgilerini_yukarida_goster(self,satir,sutun):

        tc = self.table.item(satir,0).text()
        kisiBilgileri =veriTabani.vt.tc_ile_kisi_bilgileri(tc)
        veriTabani.vt.hastanın_bütün_bilgileri(tc)


        #kişinin yaşını hesaplamak için
        dogum_tarihi = self.table.item(satir,4).text()
        kisinin_yasi = self.yas_hesapla(dogum_tarihi)

        self.kisi_yasi.setText(kisinin_yasi)
        self.kisi_tc.setText(kisiBilgileri[1])
        self.kisi_adi.setText(kisiBilgileri[2])
        self.kisi_soyadi.setText(kisiBilgileri[3])
        self.kisi_dogum_tarihi.setText(kisiBilgileri[5])
        self.kisi_cinsiyet.setText(kisiBilgileri[7])


    # Kişi Listele butonuna basıldığında tüm hastaları listeler
    def kisi_listele(self):
        self.sorguButon_inner = ""
        self.sorguButon_and = ""
        self.izlem_butonlarini_gizle()
        self.tabloyu_sıfırla()
        liste = veriTabani.vt.kriter_ile_hastaları_listele(self.sorguButon_inner, self.sorguButon_and)
        self.tabloyaListele(liste)

    # Erkek Listele butonuna basıldığında tüm erkek hastaları listeler
    def erkek_Listele(self):
        self.sorguButon_inner = "inner join kisi_durumu kd on has.kisi_no = kd.kisi_no "
        self.sorguButon_and = "and kd.durum_no = 1"
        self.izlem_butonlarini_gizle()
        self.tabloyu_sıfırla()
        liste = veriTabani.vt.kriter_ile_hastaları_listele(self.sorguButon_inner,self.sorguButon_and)
        self.tabloyaListele(liste)

    # 15-49Kadın Listele butonuna basıldığında tüm 15-49Kadın hastaları listeler
    def kadin_listele(self):
        self.sorguButon_inner = "inner join kisi_durumu kd on has.kisi_no = kd.kisi_no "
        self.sorguButon_and = "and kd.durum_no = 3"
        self.izlem_butonlarini_gizle()
        self.kadin_izlem_butonu.setVisible(True)
        self.tabloyu_sıfırla()
        liste = veriTabani.vt.kriter_ile_hastaları_listele(self.sorguButon_inner,self.sorguButon_and)
        self.tabloyaListele(liste)

    # Bebek Listele butonuna basıldığında tüm Bebek hastaları listeler
    def bebek_listele(self):
        self.sorguButon_inner = "inner join kisi_durumu kd on has.kisi_no = kd.kisi_no "
        self.sorguButon_and = "and kd.durum_no = 4"
        self.izlem_butonlarini_gizle()
        self.bebek_izlem_butonu.setVisible(True)
        self.bebek_asi_takibi_butonu.setVisible(True)
        self.tabloyu_sıfırla()
        liste = veriTabani.vt.kriter_ile_hastaları_listele(self.sorguButon_inner,self.sorguButon_and)
        self.tabloyaListele(liste)

    # Çocuk Listele butonuna basıldığında tüm Çocuk hastaları listeler
    def cocuk_listele(self):
        self.sorguButon_inner = "inner join kisi_durumu kd on has.kisi_no = kd.kisi_no "
        self.sorguButon_and = "and kd.durum_no = 5"
        self.izlem_butonlarini_gizle()
        self.cocuk_izlem_butonu.setVisible(True)
        self.cocuk_asi_takibi_butonu.setVisible(True)
        self.tabloyu_sıfırla()
        liste = veriTabani.vt.kriter_ile_hastaları_listele(self.sorguButon_inner,self.sorguButon_and)
        self.tabloyaListele(liste)

    # Lohusa Listele butonuna basıldığında tüm Lohusa hastaları listeler
    def lohusa_listele(self):
        self.sorguButon_inner = "inner join kisi_durumu kd on has.kisi_no = kd.kisi_no "
        self.sorguButon_and = "and kd.durum_no = 6"
        self.izlem_butonlarini_gizle()
        self.lohusa_izlem_butonu.setVisible(True)
        self.tabloyu_sıfırla()
        liste = veriTabani.vt.kriter_ile_hastaları_listele(self.sorguButon_inner,self.sorguButon_and)
        self.tabloyaListele(liste)

    # Gebe Listele butonuna basıldığında tüm Gebe hastaları listeler
    def gebe_listele(self):
        self.sorguButon_inner = "inner join kisi_durumu kd on has.kisi_no = kd.kisi_no "
        self.sorguButon_and = "and kd.durum_no = 7"
        self.izlem_butonlarini_gizle()
        self.gebe_izlem_butonu.setVisible(True)
        self.tabloyu_sıfırla()
        liste = veriTabani.vt.kriter_ile_hastaları_listele(self.sorguButon_inner,self.sorguButon_and)
        self.tabloyaListele(liste)

    # 65 Yaş Üstü Listele butonuna basıldığında tüm 65 Yaş Üstü hastaları listeler
    def altmisBesUstu_listele(self):
        self.sorguButon_inner = "inner join kisi_durumu kd on has.kisi_no = kd.kisi_no "
        self.sorguButon_and = "and kd.durum_no = 8"
        self.izlem_butonlarini_gizle()

        self.tabloyu_sıfırla()
        liste = veriTabani.vt.kriter_ile_hastaları_listele(self.sorguButon_inner,self.sorguButon_and)
        self.tabloyaListele(liste)


    #Arama Butonuna basıldığı zaman devreye giren fonksiyon
    def arama_butonu(self):

        filtreleme = self.kriter_cb.currentText()
        arama_cubugu = self.arama_line.text()
        arananListe = veriTabani.vt.aramaButonu_kisiListesi(arama_cubugu,filtreleme,self.sorguButon_inner,self.sorguButon_and)
        self.tabloyaListele(arananListe)

    # Temizle Butonuna basıldığı zaman devreye giren fonksiyon
    def temizle_butonu(self):
        self.kriter_cb.setCurrentIndex(0)
        self.arama_line.setText("")
        liste = veriTabani.vt.temizleButonu_kisiListesi(self.sorguButon_inner,self.sorguButon_and)
        self.tabloyaListele(liste)

    def etf_kisi_karti_fonksiyonu(self):

        secili_satir = self.table.currentRow()

        if secili_satir != -1:
            # Tabloda bir satır seçili, o zaman ilerleyebiliriz
            self.etf_karti = etfKartiHemsire.EtfKartiHemsire()
            self.etf_karti.show()
            self.table.clearSelection()
            self.table.setCurrentCell(-1, -1)

        else:
            # Hiçbir satıra tıklanmamış
            self.statusBar().showMessage("Listeden hasta seçiniz",2500)

    def kisi_karti_fonksiyonu(self):
        secili_satir = self.table.currentRow()

        if secili_satir != -1:
            # Tabloda bir satır seçili, o zaman ilerleyebiliriz
            self.kisi_karti = kisiKartiHemsire.KisiKartiHemsire()
            self.kisi_karti.show()
            self.table.clearSelection()
            self.table.setCurrentCell(-1, -1)

        else:
            # Hiçbir satıra tıklanmamış
            self.statusBar().showMessage("Listeden hasta seçiniz",2500)




    # Hastanın doğum tarihine göre yaş hesaplar ve hastanın yaşını yukarda gösterir
    def yas_hesapla(self,dogum_tarihi):
        try:
            dogum = datetime.strptime(dogum_tarihi, "%Y-%m-%d")
            bugun = datetime.now()

            fark = bugun - dogum
            toplam_gun = fark.days
            toplam_ay = toplam_gun // 30

            if toplam_gun < 0:
                return "---"

            # 1. SENARYO: 1 aydan küçükse (Günlük)
            if toplam_gun < 30:
                return f"{toplam_gun} Günlük"

            # 2. SENARYO: 1 ay ile 24 ay arası (Aylık)
            elif toplam_ay < 24:
                return f"{toplam_ay} Aylık"

            # 3. SENARYO: 2 yaş ve üstü (Yıllık)
            else:
                yil = bugun.year - dogum.year
                # Doğum günü henüz gelmediyse 1 yaş düşüyoruz
                if (bugun.month, bugun.day) < (dogum.month, dogum.day):
                    yil -= 1
                return f"{yil} Yaş"

        except Exception as e:
            print(f"Yaş Hesaplanamadı: {e}")
            return "-----"


    #normal kişileri listelemek için (arama_temizleme_butonu)
    def tabloyaListele(self,liste):
        tablo_basliklari = ["T.C. Kimlik No","Adı","Soyadı","Telefon Numarası","Doğum Tarihi","Doğum Yeri",
                            "Cinsiyet","Kan Grubu","Anne Adı","Anne T.C.","Baba Adı","Baba T.C.",
                            "Medeni Hal","Aile Hekimi"]
        self.table.clear()
        self.table.setColumnCount(len(tablo_basliklari))
        self.table.setHorizontalHeaderLabels(tablo_basliklari)
        self.table.setRowCount(len(liste))

        for satirIndex,satirListe in enumerate(liste):
            for sutunIndex,eleman in enumerate(satirListe):
                item = QtWidgets.QTableWidgetItem(str(eleman))
                item.setTextAlignment(Qt.AlignCenter)
                self.table.setItem(satirIndex,sutunIndex,item)

    def tabloyu_sıfırla(self):
        self.kriter_cb.setCurrentIndex(0)
        self.arama_line.setText("")
        self.table.clear()

    def muayene_ac_fonksiyonu(self):
        secili_satir = self.table.currentRow()

        if(secili_satir != -1):
            self.muayene_ac = hemsireMuayeneEkrani.HemsireMuayeneEkrani()
            self.muayene_ac.show()
            self.table.clearSelection()
            self.table.setCurrentCell(-1,-1)
        else:
            # Hiçbir satıra tıklanmamış
            self.statusBar().showMessage("Listeden hasta seçiniz",2500)

    def asi_karti_fonkisyonu(self):
        secili_satir = self.table.currentRow()

        if (secili_satir != -1):
            self.asi_karti = hemsireAsiKarti.HemsireAsiKarti()
            self.asi_karti.show()
            self.table.clearSelection()
            self.table.setCurrentCell(-1, -1)
        else:
            # Hiçbir satıra tıklanmamış
            self.statusBar().showMessage("Listeden hasta seçiniz", 2500)

    def izlem_butonlarini_gizle(self):
        self.kadin_izlem_butonu.setVisible(False)
        self.bebek_izlem_butonu.setVisible(False)
        self.cocuk_izlem_butonu.setVisible(False)
        self.lohusa_izlem_butonu.setVisible(False)
        self.gebe_izlem_butonu.setVisible(False)
        self.bebek_asi_takibi_butonu.setVisible(False)
        self.cocuk_asi_takibi_butonu.setVisible(False)

    def kadin_izlem_fonksiyonu(self):
        secili_satir = self.table.currentRow()

        if (secili_satir != -1):
            self.kadin_izlem = hemsireKadinIzlem.HemsireKadinIzlem()
            self.kadin_izlem.show()
            self.table.clearSelection()
            self.table.setCurrentCell(-1, -1)
        else:
            # Hiçbir satıra tıklanmamış
            self.statusBar().showMessage("Listeden hasta seçiniz", 2500)

    def bebek_izlem_fonksiyonu(self):
        secili_satir = self.table.currentRow()

        if (secili_satir != -1):
            self.bebek_izlem = hemsireBebekIzlem.HemsireBebekIzlem()
            self.bebek_izlem.show()
            self.table.clearSelection()
            self.table.setCurrentCell(-1, -1)
        else:
            # Hiçbir satıra tıklanmamış
            self.statusBar().showMessage("Listeden hasta seçiniz", 2500)

    def cocuk_izlem_fonksiyonu(self):
        secili_satir = self.table.currentRow()

        if (secili_satir != -1):
            self.cocuk_izlem = hemsireCocukIzlem.HemsireCocukIzlem()
            self.cocuk_izlem.show()
            self.table.clearSelection()
            self.table.setCurrentCell(-1, -1)
        else:
            # Hiçbir satıra tıklanmamış
            self.statusBar().showMessage("Listeden hasta seçiniz", 2500)

    def lohusa_izlem_fonksiyonu(self):
        secili_satir = self.table.currentRow()

        if (secili_satir != -1):
            self.lohusa_izlem = hemsireLohusaIzlem.HemsireLohusaIzlem()
            pencere_geometrisi = self.lohusa_izlem.frameGeometry()  # Pencerenin boyutlarını al
            ekran_merkezi = QDesktopWidget().availableGeometry().center()  # Monitörün tam merkez noktasını bul
            pencere_geometrisi.moveCenter(ekran_merkezi)  # Pencerenin merkezini, monitörün merkezine taşı
            self.lohusa_izlem.move(pencere_geometrisi.topLeft())  # Pencereyi yeni koordinatına oturt
            self.lohusa_izlem.show()
            self.table.clearSelection()
            self.table.setCurrentCell(-1, -1)
        else:
            # Hiçbir satıra tıklanmamış
            self.statusBar().showMessage("Listeden hasta seçiniz", 2500)

    def gebe_izlem_fonksiyonu(self):
        secili_satir = self.table.currentRow()

        if (secili_satir != -1):
            self.gebe_izlem = hemsireGebeIzlem.HemsireGebeIzlem()
            pencere_geometrisi = self.gebe_izlem.frameGeometry()  # Pencerenin boyutlarını al
            ekran_merkezi = QDesktopWidget().availableGeometry().center()  # Monitörün tam merkez noktasını bul
            pencere_geometrisi.moveCenter(ekran_merkezi)  # Pencerenin merkezini, monitörün merkezine taşı
            self.gebe_izlem.move(pencere_geometrisi.topLeft())  # Pencereyi yeni koordinatına oturt
            self.gebe_izlem.show()
            self.table.clearSelection()
            self.table.setCurrentCell(-1, -1)
        else:
            # Hiçbir satıra tıklanmamış
            self.statusBar().showMessage("Listeden hasta seçiniz", 2500)

    def bebek_asi_takibi_fonksiyonu(self):
        secili_satir = self.table.currentRow()

        if (secili_satir != -1):
            self.bebek_asi_takibi_paneli = hemsireBebekAsiTakibi.HemsireBebekAsiTakibi()
            pencere_geometrisi = self.bebek_asi_takibi_paneli.frameGeometry()  # Pencerenin boyutlarını al
            ekran_merkezi = QDesktopWidget().availableGeometry().center()  # Monitörün tam merkez noktasını bul
            pencere_geometrisi.moveCenter(ekran_merkezi)  # Pencerenin merkezini, monitörün merkezine taşı
            self.bebek_asi_takibi_paneli.move(pencere_geometrisi.topLeft())  # Pencereyi yeni koordinatına oturt
            self.bebek_asi_takibi_paneli.show()
            self.table.clearSelection()
            self.table.setCurrentCell(-1, -1)
        else:
            # Hiçbir satıra tıklanmamış
            self.statusBar().showMessage("Listeden hasta seçiniz", 2500)

    def cocuk_asi_takibi_fonksiyonu(self):
        secili_satir = self.table.currentRow()

        if (secili_satir != -1):
            self.cocuk_asi_takibi_paneli = hemsireBebekAsiTakibi.HemsireBebekAsiTakibi()
            pencere_geometrisi = self.cocuk_asi_takibi_paneli.frameGeometry()  # Pencerenin boyutlarını al
            ekran_merkezi = QDesktopWidget().availableGeometry().center()  # Monitörün tam merkez noktasını bul
            pencere_geometrisi.moveCenter(ekran_merkezi)  # Pencerenin merkezini, monitörün merkezine taşı
            self.cocuk_asi_takibi_paneli.move(pencere_geometrisi.topLeft())  # Pencereyi yeni koordinatına oturt
            self.cocuk_asi_takibi_paneli.show()
            self.table.clearSelection()
            self.table.setCurrentCell(-1, -1)
        else:
            # Hiçbir satıra tıklanmamış
            self.statusBar().showMessage("Listeden hasta seçiniz", 2500)

    def girisEkraninaDonFonksiyonu(self):
        QApplication.closeAllWindows()
        self.giris = girisEkrani.GirisEkrani()
        self.giris.show()