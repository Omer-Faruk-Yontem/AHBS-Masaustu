from PyQt5 import QtWidgets, uic
from PyQt5.QtCore import Qt

from PyQt5.QtWidgets import QDesktopWidget

import hemsireYeniBebekIzlem
import hemsireYeniKadinIzlem
import veriTabani

class HemsireBebekIzlem(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        # 1. ADIM: Qt Designer'da yaptığın tasarımı yüklüyoruz
        try:
            uic.loadUi('hemsireBebekIzlem.ui', self)
        except FileNotFoundError :
            print("Hata : .ui dosyası bulunamadi")
        self.kisiBilgileriDoldur()
        self.bebek_izlem_gecmisi()
        self.bebek_izlem_tablosu.cellClicked.connect(self.tablodan_yukari_aktar)

        self.yeni_bebek_izlem_butonu.clicked.connect(self.yeni_Izlem)

    def kisiBilgileriDoldur(self):

        self.kisi_tc.setText(veriTabani.seciliHastaBilgisi.tc)
        self.kisi_adi.setText(veriTabani.seciliHastaBilgisi.ad)
        self.kisi_soyadi.setText(veriTabani.seciliHastaBilgisi.soyad)
        self.kisi_cinsiyet.setText(veriTabani.seciliHastaBilgisi.cinsiyet)
        self.kisi_kan.setText(veriTabani.seciliHastaBilgisi.kan_grubu)
        self.kisi_tel.setText(veriTabani.seciliHastaBilgisi.telefon_no)
        self.kisi_dogum_tarihi.setText(veriTabani.seciliHastaBilgisi.dogum_tarihi)
        self.kisi_medeni_hal.setText(veriTabani.seciliHastaBilgisi.medeni_hal)

    def bebek_izlem_gecmisi(self):
        # Seçili hastanın bebek izlem verilerini veritabanından çekiyoruz
        liste = veriTabani.vt.bebekIzlemleriDon(veriTabani.seciliHastaBilgisi.kisi_no)
        self.bebekTabloyaListele(liste)

    def bebekTabloyaListele(self, liste):
        # Bebek izlem tablosunun başlıklarını SQL sorgumuzdaki sıraya göre ayarlıyoruz
        tablo_basliklari = ["İzlem Tarihi", "Nabız", "Boy (cm)", "Kilo (kg)", "Kafa Çapı (cm)",
                            "Ön Fontanel", "Arka Fontanel", "Beslenme Durumu", "Hemşire Açıklaması"]

        self.bebek_izlem_tablosu.clear()
        self.bebek_izlem_tablosu.setColumnCount(len(tablo_basliklari))
        self.bebek_izlem_tablosu.setHorizontalHeaderLabels(tablo_basliklari)
        self.bebek_izlem_tablosu.setRowCount(len(liste))

        for satirIndex, satirListe in enumerate(liste):
            for sutunIndex, eleman in enumerate(satirListe):
                # Ekranda "None" yazısı görünmemesi için ufak bir güvenlik kalkanı
                yazi = str(eleman) if eleman is not None else ""

                item = QtWidgets.QTableWidgetItem(yazi)
                item.setTextAlignment(Qt.AlignCenter)  # Yazıları hücrenin tam ortasına hizala
                self.bebek_izlem_tablosu.setItem(satirIndex, sutunIndex, item)

    def tablodan_yukari_aktar(self, satir, sutun):
        # 1. Sütunlardan verileri hücre hücre çekiyoruz
        tarih = self.bebek_izlem_tablosu.item(satir, 0).text() if self.bebek_izlem_tablosu.item(satir, 0) else ""
        nabiz = self.bebek_izlem_tablosu.item(satir, 1).text() if self.bebek_izlem_tablosu.item(satir, 1) else ""
        boy = self.bebek_izlem_tablosu.item(satir, 2).text() if self.bebek_izlem_tablosu.item(satir, 2) else ""
        kilo = self.bebek_izlem_tablosu.item(satir, 3).text() if self.bebek_izlem_tablosu.item(satir, 3) else ""
        kafa_capi = self.bebek_izlem_tablosu.item(satir, 4).text() if self.bebek_izlem_tablosu.item(satir, 4) else ""
        on_fontanel = self.bebek_izlem_tablosu.item(satir, 5).text() if self.bebek_izlem_tablosu.item(satir, 5) else ""
        arka_fontanel = self.bebek_izlem_tablosu.item(satir, 6).text() if self.bebek_izlem_tablosu.item(satir,
                                                                                                        6) else ""
        beslenme = self.bebek_izlem_tablosu.item(satir, 7).text() if self.bebek_izlem_tablosu.item(satir, 7) else ""
        aciklama = self.bebek_izlem_tablosu.item(satir, 8).text() if self.bebek_izlem_tablosu.item(satir, 8) else ""

        # 2. Çektiğimiz verileri doğrudan yüklediğin arayüzdeki (UI) kutulara basıyoruz
        self.tarih.setText(tarih)
        self.nabiz.setText(nabiz)
        self.boy.setText(boy)
        self.kilo.setText(kilo)
        self.kafa_capi.setText(kafa_capi)
        self.on_fontanel.setText(on_fontanel)
        self.arka_fontanel.setText(arka_fontanel)

        # Güncel UI dosyandaki nesne isimlendirmesine göre
        self.beslenme.setText(beslenme)

        # Açıklama büyük metin kutusu olduğu için setPlainText ile aktarılıyor
        self.aciklama.setPlainText(aciklama)

    def yeni_Izlem(self):
        self.bebekIzlemPaneli = hemsireYeniBebekIzlem.HemsireYeniBebekIzlem()

        # --- PENCEREYİ EKRANIN ORTASINA ALMA KODLARI ---
        pencere_geometrisi = self.bebekIzlemPaneli.frameGeometry()  # Pencerenin boyutlarını al
        ekran_merkezi = QDesktopWidget().availableGeometry().center()  # Monitörün tam merkez noktasını bul
        pencere_geometrisi.moveCenter(ekran_merkezi)  # Pencerenin merkezini, monitörün merkezine taşı
        self.bebekIzlemPaneli.move(pencere_geometrisi.topLeft())  # Pencereyi yeni koordinatına oturt
        # ----------------------------------------------
        self.bebekIzlemPaneli.guncellendiSinyaliYeniBebekIzlem.connect(self.bebek_izlem_gecmisi)
        #self.kadinIzlemPaneli.guncellendiSinyaliYeniKadinIzlem.connect(self.kadin_izlem_gecmisi)
        self.bebekIzlemPaneli.show()