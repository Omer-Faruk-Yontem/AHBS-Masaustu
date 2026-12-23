from PyQt5 import QtWidgets, uic
from PyQt5.QtCore import pyqtSignal
from PyQt5.QtWidgets import QApplication, QMessageBox
import veriTabani


class AdminHemsirePaneli(QtWidgets.QMainWindow):


    def __init__(self):
        super().__init__()
        # 1. ADIM: Qt Designer'da yaptığın tasarımı yüklüyoruz
        try:
            uic.loadUi('admin/adminHemsirePaneli.ui', self)
        except FileNotFoundError :
            print("Hata : .ui dosyası bulunamadi")


        self.hemsireListesi = veriTabani.vt.hemsireleriDon()
        self.hemsirelerTablosuListele()
        self.hemsire_tablosu.cellClicked.connect(self.tablodan_yukari_aktar)
        self.cb_aktif2.currentIndexChanged.connect(self.aktifSecildi)
        self.yeni_kaydet_butonu.clicked.connect(self.yeniHemsireKaydet)
        self.guncelle_butonu.clicked.connect(self.hemsireBilgileriniGuncelle)
        self.aktif_guncelle_butonu.clicked.connect(self.hemsireAktiflikDurumunuGuncelle)

    def ekraniGuncelle(self):
        self.hemsireListesi = veriTabani.vt.hemsireleriDon()
        self.hemsirelerTablosuListele()
        # 1. Metin kutularını sıfırla
        self.adi.clear()
        self.soyadi.clear()
        self.tecr.clear()
        self.kullanici_adi.clear()
        self.parola.clear()

    def hemsirelerTablosuListele(self):
        self.hemsire_tablosu.setRowCount(0)

        self.hemsire_tablosu.setColumnCount(9)

        # 1. DÜZELTME: Başlıkları yeni SQL sorgumuzun indeks sırasına göre hizaladık
        self.hemsire_tablosu.setHorizontalHeaderLabels([
            "Hemşire No", "Ad", "Soyad", "Tecrübe (Yıl)",
            "Kullanıcı Adı", "Parola", "Görev Yeri (ASM)",
            "Bağlı Olduğu Hekim", "Aktif Mi"
        ])

        # Sütun genişliklerini içeriğe göre otomatik ayarlar
        self.hemsire_tablosu.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.ResizeToContents)

        # 2. DÜZELTME: hekimListesi yerine hemsireListesi'ni okuyoruz
        for satir_indeksi, satir_verisi in enumerate(self.hemsireListesi):
            # Arayüzde yeni bir satır açıyoruz
            self.hemsire_tablosu.insertRow(satir_indeksi)

            # O satırın içindeki hücreleri (sütunları) dolduruyoruz
            for sutun_indeksi, hucre_verisi in enumerate(satir_verisi):

                # Profesyonel Dokunuş: 7. sütun (Hekim No) boşsa ekranda daha şık dursun
                gosterilecek_veri = str(hucre_verisi)
                if sutun_indeksi == 7 and hucre_verisi is None:
                    gosterilecek_veri = "Atanmadı"

                hucre_item = QtWidgets.QTableWidgetItem(gosterilecek_veri)
                self.hemsire_tablosu.setItem(satir_indeksi, sutun_indeksi, hucre_item)

    def tablodan_yukari_aktar(self, satir, sutun):
        # 1. Hekimler tablosu yerine hemsire_tablosu'ndan verileri çekiyoruz
        tablo_hemsire_no = self.hemsire_tablosu.item(satir, 0).text() if self.hemsire_tablosu.item(satir, 0) else ""
        tablo_ad = self.hemsire_tablosu.item(satir, 1).text() if self.hemsire_tablosu.item(satir, 1) else ""
        tablo_soyad = self.hemsire_tablosu.item(satir, 2).text() if self.hemsire_tablosu.item(satir, 2) else ""
        tablo_tecrube = self.hemsire_tablosu.item(satir, 3).text() if self.hemsire_tablosu.item(satir, 3) else ""
        tablo_kullanici_adi = self.hemsire_tablosu.item(satir, 4).text() if self.hemsire_tablosu.item(satir, 4) else ""
        tablo_parola = self.hemsire_tablosu.item(satir, 5).text() if self.hemsire_tablosu.item(satir, 5) else ""
        tablo_yer = self.hemsire_tablosu.item(satir, 6).text() if self.hemsire_tablosu.item(satir, 6) else ""
        tablo_hekim_no = self.hemsire_tablosu.item(satir, 7).text() if self.hemsire_tablosu.item(satir, 7) else ""
        tablo_aktif = self.hemsire_tablosu.item(satir, 8).text() if self.hemsire_tablosu.item(satir, 8) else ""

        # 2. Çektiğimiz verileri tasarım kutularına basıyoruz
        # (Not: Qt Designer'da bu kutuların isimlerini hekim yerine hemsire olarak değiştirdiğini varsaydım.
        #  Eğer arayüzdeki isimleri farklıysa g_hemsire_no vb. kısımları kendi tasarımına göre güncelleyebilirsin.)

        self.aktif_hemsire_no.setText(tablo_hemsire_no)
        self.g_hemsire_no.setText(tablo_hemsire_no)
        self.g_adi.setText(tablo_ad)
        self.g_soyadi.setText(tablo_soyad)
        self.g_tecr.setText(tablo_tecrube)
        self.g_kullanici_adi.setText(tablo_kullanici_adi)
        self.g_parola.setText(tablo_parola)

    def aktifSecildi(self):
        secilen_metin = self.cb_aktif2.currentText()
        self.aktif2.setText(secilen_metin)

    def yeniHemsireKaydet(self):
        # 1. Kutulardaki metinleri alıp sağındaki solundaki boşlukları temizliyoruz
        yeni_ad = self.adi.text().strip()
        yeni_soyad = self.soyadi.text().strip()
        yeni_tecrube = self.tecr.text().strip()
        yeni_k_adi = self.kullanici_adi.text().strip()
        yeni_parola = self.parola.text().strip()

        # 2. Zorunlu alan kontrolü
        if not yeni_ad or not yeni_soyad  or not yeni_k_adi or not yeni_parola:
            QMessageBox.warning(self, "Uyarı", "Lütfen tüm alanları doldurunuz!")
            return

        # 3. Tecrübe kısmına sadece sayı girilmiş mi kontrolü
        if not yeni_tecrube.isdigit():
            QMessageBox.warning(self, "Uyarı", "Tecrübe alanı sadece sayılardan oluşmalıdır!")
            return

        # 4. Kullanıcı adı 3 tabloda da (Admin, Hekim, Hemşire) benzersiz mi kontrolü
        # (Yeni kayıt olduğu için güncellenen_hekim_no yerine -1 gönderiyoruz)
        kullanici_var_mi = veriTabani.vt.kullanici_adiKullanildiMiKontrolu(yeni_k_adi)

        if kullanici_var_mi:
            QMessageBox.warning(self, "Kayıt Hatası",
                                "Bu kullanıcı adı sistemde zaten kullanılıyor! Lütfen başka bir kullanıcı adı belirleyiniz.")
            return

        # 5. Her şey tamamsa onay al ve kaydet
        soru = QMessageBox.question(self, "Onay Penceresi",
                                    f"{yeni_ad} {yeni_soyad} isimli hemşire sisteme kaydedilsin mi?",
                                    QMessageBox.Yes | QMessageBox.No,
                                    QMessageBox.No)

        if soru == QMessageBox.Yes:
            veriTabani.vt.hemsireEkle(yeni_ad, yeni_soyad, yeni_tecrube, yeni_k_adi, yeni_parola)
            QMessageBox.information(self, "Başarılı", "Yeni hemşire başarıyla kaydedildi!")
            self.ekraniGuncelle()  # Kendi fonksiyon adına göre (ör: self.hemsirelerTablosuListele()) düzenleyebilirsin.

    def hemsireBilgileriniGuncelle(self):
        # 1. Kutulardaki metinleri alıyoruz
        hemsire_no = self.g_hemsire_no.text().strip()
        yeni_ad = self.g_adi.text().strip()
        yeni_soyad = self.g_soyadi.text().strip()
        yeni_tecrube = self.g_tecr.text().strip()
        yeni_k_adi = self.g_kullanici_adi.text().strip()
        yeni_parola = self.g_parola.text().strip()

        # 2. Güvenlik Kalkanı 1: Listeden biri seçilmiş mi?
        if not hemsire_no:
            QMessageBox.warning(self, "Uyarı", "Lütfen önce tablodan bilgileri güncellenecek hemşireyi seçiniz!")
            return

        # 3. Güvenlik Kalkanı 2: Boş alan var mı?
        if not all([yeni_ad, yeni_soyad, yeni_k_adi, yeni_parola]):
            QMessageBox.warning(self, "Uyarı", "Lütfen tüm zorunlu alanları doldurunuz!")
            return

        # 4. Güvenlik Kalkanı 3: Tecrübe sadece sayı mı?
        if not yeni_tecrube.isdigit():
            QMessageBox.warning(self, "Uyarı", "Tecrübe alanı sadece sayılardan oluşmalıdır!")
            return

        # 5. Güvenlik Kalkanı 4: Kullanıcı adı başka birinde var mı?
        kullanici_var_mi = veriTabani.vt.hemsireKullaniciAdiKontrolu(yeni_k_adi, hemsire_no)

        if kullanici_var_mi:
            QMessageBox.warning(self, "Hata",
                                "Bu kullanıcı adı sistemde zaten kullanılıyor! Lütfen başka bir tane belirleyin.")
            return

        # 6. Her şey tamamsa işlemi onayla ve veritabanına yaz
        soru = QMessageBox.question(self, "Onay Penceresi",
                                    "Hemşire bilgileri güncellensin mi?",
                                    QMessageBox.Yes | QMessageBox.No,
                                    QMessageBox.No)

        if soru == QMessageBox.Yes:
            veriTabani.vt.hemsireGuncelle(hemsire_no, yeni_ad, yeni_soyad, yeni_tecrube, yeni_k_adi, yeni_parola)
            QMessageBox.information(self, "Başarılı", "Hemşire bilgileri başarıyla güncellendi!")
            self.ekraniGuncelle()

    def hemsireAktiflikDurumunuGuncelle(self):
        # 1. Kutudaki hemşire numarasını alıyoruz
        hemsire_no = self.aktif_hemsire_no.text().strip()

        # ARTIK VERİYİ DİREKT LİNE EDİT'TEN OKUYORUZ
        secilen_durum = self.aktif2.text().strip()

        # 2. Güvenlik Kalkanı: Boş alan kontrolü
        if not hemsire_no:
            QMessageBox.warning(self, "Uyarı", "Lütfen önce tablodan aktiflik durumu değişecek hemşireyi seçiniz!")
            return

        if not secilen_durum:
            QMessageBox.warning(self, "Uyarı", "Lütfen aktiflik durumunu (1 veya 0) seçiniz!")
            return

        # Ekstra Güvenlik: Kullanıcı LineEdit'e eliyle 1 veya 0 harici bir şey yazarsa engelle
        if secilen_durum not in ["0", "1"]:
            QMessageBox.warning(self, "Hata", "Aktiflik durumu sadece '1' (Aktif) veya '0' (Pasif) olabilir!")
            return

        # 3. Yöneticiye onay sorusu
        durum_metni = "Aktif (1)" if secilen_durum == "1" else "Pasif (0)"
        soru = QMessageBox.question(self, "Onay Penceresi",
                                    f"Seçilen hemşire {durum_metni} durumuna getirilecek. Onaylıyor musunuz?",
                                    QMessageBox.Yes | QMessageBox.No,
                                    QMessageBox.No)

        # 4. Onay verildiyse güncellemeyi yap ve tabloyu yenile
        if soru == QMessageBox.Yes:
            veriTabani.vt.hemsireAktiflikGuncelle(hemsire_no, secilen_durum)
            QMessageBox.information(self, "Başarılı", "Hemşire aktiflik durumu başarıyla güncellendi!")
            self.ekraniGuncelle()
            self.aktif2.clear()
            self.cb_aktif2.setCurrentIndex(-1)