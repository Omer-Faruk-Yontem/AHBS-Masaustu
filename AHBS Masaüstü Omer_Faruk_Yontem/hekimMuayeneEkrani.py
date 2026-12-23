from PyQt5 import QtWidgets, uic
from PyQt5.QtCore import Qt

import hekimKronikHastalikEkle
import hekimMuayeneAc
import veriTabani

class HekimMuayeneEkrani(QtWidgets.QMainWindow):

    def __init__(self):
        super().__init__()
        # 1. ADIM: Qt Designer'da yaptığın tasarımı yüklüyoruz
        try:
            uic.loadUi('hekimMuayeneEkrani.ui', self)
        except FileNotFoundError :
            print("Hata : .ui dosyası bulunamadi")


        self.kisiBilgileriDoldur()
        self.kronikHastaliklariGoster()
        self.muayene_tablosunu_listele()

        #self.iptal_butonu.clicked.connect(self.close)
        self.muayene_tablosu.cellClicked.connect(self.tablodan_yukari_aktar)
        self.yeni_muayene_butonu.clicked.connect(self.yeniMuayene)
        self.kronik_ekle_butonu.clicked.connect(self.kronikPanelFonksiyonu)


    def kisiBilgileriDoldur(self):
        self.kisi_tc.setText(veriTabani.seciliHastaBilgisi.tc)
        self.kisi_adi.setText(veriTabani.seciliHastaBilgisi.ad)
        self.kisi_soyadi.setText(veriTabani.seciliHastaBilgisi.soyad)
        self.kisi_cinsiyet.setText(veriTabani.seciliHastaBilgisi.cinsiyet)
        self.kisi_kan.setText(veriTabani.seciliHastaBilgisi.kan_grubu)
        self.kisi_tel.setText(veriTabani.seciliHastaBilgisi.telefon_no)
        self.kisi_dogum_tarihi.setText(veriTabani.seciliHastaBilgisi.dogum_tarihi)
        self.kisi_medeni_hal.setText(veriTabani.seciliHastaBilgisi.medeni_hal)

    def kronikPanelFonksiyonu(self):
        self.kronikHastalikEklePaneli = hekimKronikHastalikEkle.HekimKronikHastalikEkle()
        self.kronikHastalikEklePaneli.guncellendiSinyaliKronik.connect(self.kronikHastaliklariGoster)
        self.kronikHastalikEklePaneli.show()


    def kronikHastaliklariGoster(self):
        liste = veriTabani.vt.kronik_hastalıklar_listesi(veriTabani.seciliHastaBilgisi.kisi_no)
        if liste and len(liste) > 1:
            self.kronik_bilgi.setPlainText(liste[1])
            self.kronik_tarih.setStyleSheet("color: red;")
            self.kronik_tarih.setText(str(liste[2]))
        else:
            self.kronik_bilgi.clear()

    def yeniMuayene(self):
        self.hastaMuayene = hekimMuayeneAc.HekimMuayeneAc()

        # son pencerenin ortasında acma kodu
        ana_x = self.x()
        ana_y = self.y()
        ana_genislik = self.width()
        ana_yukseklik = self.height()
        panel_genislik = self.hastaMuayene.width()
        panel_yukseklik = self.hastaMuayene.height()
        merkez_x = ana_x + (ana_genislik - panel_genislik) // 2
        merkez_y = ana_y + (ana_yukseklik - panel_yukseklik) // 2
        self.hastaMuayene.move(merkez_x, merkez_y)

        self.hastaMuayene.guncellendiSinyaliYeniMuayene.connect(self.muayene_tablosunu_listele)
        self.hastaMuayene.show()

    def muayene_tablosunu_listele(self):
        hastanınMuayeneListesi = veriTabani.vt.hastanınMuayeneBilgileri(veriTabani.seciliHastaBilgisi.kisi_no)

        tablo_basliklari = ["Muayene Tarihi","Tanilar","Verilen İlaçlar ve Dozu","Rapor Türü","İstirahat Süresi",
                            "Hastanın Şikayetleri","Doktorun Bulguları"]
        self.muayene_tablosu.clear()
        self.muayene_tablosu.setColumnCount(len(tablo_basliklari))
        self.muayene_tablosu.setHorizontalHeaderLabels(tablo_basliklari)
        self.muayene_tablosu.setRowCount(len(hastanınMuayeneListesi))

        # Veritabanı sütun indekslerini senin başlıklarının sırasına göre eşleştiriyoruz:
        # Tarih(1), Tanı(4), İlaç(5), Rapor Türü(6), İstirahat Süresi(7), Şikayet(3), Bulgu(2)
        istenen_sira = [1, 4, 5, 6, 7, 3, 2]

        for satirIndex, satirListe in enumerate(hastanınMuayeneListesi):
            # Artık kör bir şekilde değil, senin haritana göre döngü kuruyoruz
            for tabloSutunIndex, dbSutunIndex in enumerate(istenen_sira):
                eleman = satirListe[dbSutunIndex]

                # Eğer veritabanından boş (None) gelirse ekranda "None" yazmasın, boşluk bıraksın
                yazilacak_metin = str(eleman) if eleman is not None else ""

                item = QtWidgets.QTableWidgetItem(yazilacak_metin)
                item.setTextAlignment(Qt.AlignCenter)
                self.muayene_tablosu.setItem(satirIndex, tabloSutunIndex, item)

    def tablodan_yukari_aktar(self, satir, sutun):
        # 1. Tıklanan satırdaki hücreleri tek tek alıp içindeki yazıları çekiyoruz.
        # Eğer hücre boşsa hata vermemesi için "if ... else ''" ile güvenlik kalkanı koyuyoruz.

        tarih = self.muayene_tablosu.item(satir, 0).text() if self.muayene_tablosu.item(satir, 0) else ""
        tani = self.muayene_tablosu.item(satir, 1).text() if self.muayene_tablosu.item(satir, 1) else ""
        ilac = self.muayene_tablosu.item(satir, 2).text() if self.muayene_tablosu.item(satir, 2) else ""
        rapor = self.muayene_tablosu.item(satir, 3).text() if self.muayene_tablosu.item(satir, 3) else ""
        sure = self.muayene_tablosu.item(satir, 4).text() if self.muayene_tablosu.item(satir, 4) else ""
        sikayet = self.muayene_tablosu.item(satir, 5).text() if self.muayene_tablosu.item(satir, 5) else ""
        bulgu = self.muayene_tablosu.item(satir, 6).text() if self.muayene_tablosu.item(satir, 6) else ""

        # 2. Çektiğimiz bu yazıları doğrudan yukarıdaki tasarım kutularına basıyoruz.
        self.tarih.setText(tarih)
        self.tani_textEdit.setPlainText(tani)
        self.ilac_textEdit.setPlainText(ilac)
        self.rapor.setText(rapor)
        self.rapor_suresi.setText(sure)
        self.sikayet_textEdit.setPlainText(sikayet)
        self.bulgular_textEdit.setPlainText(bulgu)

