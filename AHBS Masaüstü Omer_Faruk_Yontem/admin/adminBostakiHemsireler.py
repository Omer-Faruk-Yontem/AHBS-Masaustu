from PyQt5 import QtWidgets, uic
from PyQt5.QtCore import pyqtSignal
from PyQt5.QtWidgets import QApplication, QMessageBox
import veriTabani


class AdminBostakiHemsireler(QtWidgets.QMainWindow):
    hemsire_secildi_sinyali = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        # 1. ADIM: Qt Designer'da yaptığın tasarımı yüklüyoruz
        try:
            uic.loadUi('admin/adminBostakiHemsireler.ui', self)
        except FileNotFoundError :
            print("Hata : .ui dosyası bulunamadi")
        self.hemsireListesi = veriTabani.vt.bostaki_hemsireler()
        self.hemsirelerTablosuListele()
        self.hemsire_tablosu.cellClicked.connect(self.tablodan_kutulara_aktar)
        self.hemsire_sec_butonu.clicked.connect(self.hemsireyi_sec_ve_gonder)

    def hemsirelerTablosuListele(self):
        self.hemsire_tablosu.setRowCount(0)

        # 9 yerine 7 sütun yapıyoruz (Veritabanından dönen veri sayısına eşitledik)
        self.hemsire_tablosu.setColumnCount(7)

        # Başlıkları SQL'deki sıraya göre güncelledik (Olmayan Hekim ve ASM sütunlarını çıkardık)
        self.hemsire_tablosu.setHorizontalHeaderLabels([
            "Hemşire No", "Ad", "Soyad", "Tecrübe (Yıl)",
            "Kullanıcı Adı", "Parola", "Aktif Mi"
        ])

        self.hemsire_tablosu.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        for satir_indeksi, satir_verisi in enumerate(self.hemsireListesi):
            self.hemsire_tablosu.insertRow(satir_indeksi)

            for sutun_indeksi, hucre_verisi in enumerate(satir_verisi):

                gosterilecek_veri = str(hucre_verisi)

                # Profesyonel Dokunuş: 'Aktif Mi' (6. indeks) sütununda 1 yerine okunabilir "Aktif" yazsın
                if sutun_indeksi == 6:
                    if hucre_verisi == 1:
                        gosterilecek_veri = "Aktif"
                    else:
                        gosterilecek_veri = "Pasif"

                hucre_item = QtWidgets.QTableWidgetItem(gosterilecek_veri)

                # Yazıları tam ortaya hizalamak çok daha profesyonel gösterir
                from PyQt5.QtCore import Qt
                hucre_item.setTextAlignment(Qt.AlignCenter)

                self.hemsire_tablosu.setItem(satir_indeksi, sutun_indeksi, hucre_item)

    def tablodan_kutulara_aktar(self, satir, sutun):
        # 1. Tablonun tıklanan satırındaki 0, 1 ve 2. indeksli (No, Ad, Soyad) hücreleri alıyoruz
        hemsire_no_item = self.hemsire_tablosu.item(satir, 0)
        ad_item = self.hemsire_tablosu.item(satir, 1)
        soyad_item = self.hemsire_tablosu.item(satir, 2)

        # 2. Hücrelerdeki metinleri çekiyoruz (Hücre boşsa çökmemesi için ufak bir güvenlik kontrolü)
        secilen_no = hemsire_no_item.text() if hemsire_no_item is not None else ""
        secilen_ad = ad_item.text() if ad_item is not None else ""
        secilen_soyad = soyad_item.text() if soyad_item is not None else ""

        # 3. Çekilen bu verileri arayüzdeki QLineEdit kutularına basıyoruz
        self.hemsire_no.setText(secilen_no)
        self.hemsire_adi.setText(secilen_ad)
        self.hemsire_soyadi.setText(secilen_soyad)
        # 3. SİNYALİ FIRLATAN FONKSİYON


    def hemsireyi_sec_ve_gonder(self):
        secilen_no = self.hemsire_no.text()

        # Eğer kullanıcı tablodan seçim yapmadan butona basarsa uyar
        if not secilen_no:
             QMessageBox.warning(self, "Uyarı", "Lütfen tablodan bir hemşire seçiniz!")
             return

         # Sinyali fırlat! (İçine seçilen hemşire numarasını koyarak)
        self.hemsire_secildi_sinyali.emit(secilen_no)

         # İşlem bittiği içi
        self.close()