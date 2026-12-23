from PyQt5 import QtWidgets, uic
from PyQt5.QtCore import Qt

from PyQt5.QtWidgets import QDesktopWidget

import hemsireYeniCocukIzlem
import veriTabani

class HemsireCocukIzlem(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        # 1. ADIM: Qt Designer'da yaptığın tasarımı yüklüyoruz
        try:
            uic.loadUi('hemsireCocukIzlem.ui', self)
        except FileNotFoundError :
            print("Hata : .ui dosyası bulunamadi")
        self.kisiBilgileriDoldur()
        self.cocuk_izlem_gecmisi()
        self.cocuk_izlem_tablosu.cellClicked.connect(self.tablodan_yukari_aktar)

        self.yeni_cocuk_izlem_butonu.clicked.connect(self.yeni_Izlem)

    def kisiBilgileriDoldur(self):

        self.kisi_tc.setText(veriTabani.seciliHastaBilgisi.tc)
        self.kisi_adi.setText(veriTabani.seciliHastaBilgisi.ad)
        self.kisi_soyadi.setText(veriTabani.seciliHastaBilgisi.soyad)
        self.kisi_cinsiyet.setText(veriTabani.seciliHastaBilgisi.cinsiyet)
        self.kisi_kan.setText(veriTabani.seciliHastaBilgisi.kan_grubu)
        self.kisi_tel.setText(veriTabani.seciliHastaBilgisi.telefon_no)
        self.kisi_dogum_tarihi.setText(veriTabani.seciliHastaBilgisi.dogum_tarihi)
        self.kisi_medeni_hal.setText(veriTabani.seciliHastaBilgisi.medeni_hal)

    def cocuk_izlem_gecmisi(self):
        # Seçili hastanın çocuk izlem verilerini veritabanından çekiyoruz
        liste = veriTabani.vt.cocukIzlemleriDon(veriTabani.seciliHastaBilgisi.kisi_no)
        self.cocukTabloyaListele(liste)

    def cocukTabloyaListele(self, liste):
        # Çocuk izlem tablosunun başlıklarını SQL sorgumuzdaki sıraya göre ayarlıyoruz
        tablo_basliklari = ["İzlem Tarihi", "Tansiyon", "Nabız", "Boy (cm)", "Kilo (kg)",
                            "Görme/İşitme", "Psikomotor Gelişim", "İstismar Durumu", "Açıklama"]

        self.cocuk_izlem_tablosu.clear()
        self.cocuk_izlem_tablosu.setColumnCount(len(tablo_basliklari))
        self.cocuk_izlem_tablosu.setHorizontalHeaderLabels(tablo_basliklari)
        self.cocuk_izlem_tablosu.setRowCount(len(liste))

        for satirIndex, satirListe in enumerate(liste):
            for sutunIndex, eleman in enumerate(satirListe):
                # Ekranda "None" yazısı görünmemesi için ufak bir güvenlik kalkanı
                yazi = str(eleman) if eleman is not None else ""

                item = QtWidgets.QTableWidgetItem(yazi)
                item.setTextAlignment(Qt.AlignCenter)  # Yazıları hücrenin tam ortasına hizala
                self.cocuk_izlem_tablosu.setItem(satirIndex, sutunIndex, item)

    def tablodan_yukari_aktar(self, satir, sutun):
        # 1. Sütunlardan verileri hücre hücre çekiyoruz
        tarih = self.cocuk_izlem_tablosu.item(satir, 0).text() if self.cocuk_izlem_tablosu.item(satir, 0) else ""
        tansiyon = self.cocuk_izlem_tablosu.item(satir, 1).text() if self.cocuk_izlem_tablosu.item(satir, 1) else ""
        nabiz = self.cocuk_izlem_tablosu.item(satir, 2).text() if self.cocuk_izlem_tablosu.item(satir, 2) else ""
        boy = self.cocuk_izlem_tablosu.item(satir, 3).text() if self.cocuk_izlem_tablosu.item(satir, 3) else ""
        kilo = self.cocuk_izlem_tablosu.item(satir, 4).text() if self.cocuk_izlem_tablosu.item(satir, 4) else ""
        gorme_isitme = self.cocuk_izlem_tablosu.item(satir, 5).text() if self.cocuk_izlem_tablosu.item(satir, 5) else ""
        psikomotor_degeri = self.cocuk_izlem_tablosu.item(satir, 6).text() if self.cocuk_izlem_tablosu.item(satir,
                                                                                                            6) else ""
        istismar_degeri = self.cocuk_izlem_tablosu.item(satir, 7).text() if self.cocuk_izlem_tablosu.item(satir,
                                                                                                          7) else ""
        aciklama = self.cocuk_izlem_tablosu.item(satir, 8).text() if self.cocuk_izlem_tablosu.item(satir, 8) else ""

        # 2. Çektiğimiz verileri doğrudan arayüzdeki (UI) kutulara basıyoruz
        self.tarih.setText(tarih)
        self.tansiyon.setText(tansiyon)
        self.nabiz.setText(nabiz)
        self.boy.setText(boy)
        self.kilo.setText(kilo)
        self.gorme_isitme.setText(gorme_isitme)

        # UI dosyandaki isimler kullanıldı
        self.psikomotor.setText(psikomotor_degeri)
        self.istismar.setText(istismar_degeri)

        # Açıklama büyük metin kutusu (QTextEdit) olduğu için setPlainText ile aktarılıyor
        self.aciklama.setPlainText(aciklama)

    def yeni_Izlem(self):
        self.cocukIzlemPaneli = hemsireYeniCocukIzlem.HemsireYeniCocukIzlem()

        # --- PENCEREYİ EKRANIN ORTASINA ALMA KODLARI ---
        pencere_geometrisi = self.cocukIzlemPaneli.frameGeometry()  # Pencerenin boyutlarını al
        ekran_merkezi = QDesktopWidget().availableGeometry().center()  # Monitörün tam merkez noktasını bul
        pencere_geometrisi.moveCenter(ekran_merkezi)  # Pencerenin merkezini, monitörün merkezine taşı
        self.cocukIzlemPaneli.move(pencere_geometrisi.topLeft())  # Pencereyi yeni koordinatına oturt
        # ----------------------------------------------
        self.cocukIzlemPaneli.guncellendiSinyaliYeniCocukIzlem.connect(self.cocuk_izlem_gecmisi)
        self.cocukIzlemPaneli.show()