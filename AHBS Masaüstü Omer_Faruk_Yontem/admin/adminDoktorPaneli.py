from PyQt5 import QtWidgets, uic
from PyQt5.QtCore import pyqtSignal
from PyQt5.QtWidgets import QApplication, QMessageBox, QDesktopWidget
import veriTabani
import admin.adminBostakiHemsireler


class AdminDoktorPaneli(QtWidgets.QMainWindow):


    def __init__(self):
        super().__init__()
        # 1. ADIM: Qt Designer'da yaptığın tasarımı yüklüyoruz
        try:
            uic.loadUi('admin/adminDoktorPaneli.ui', self)
        except FileNotFoundError :
            print("Hata : .ui dosyası bulunamadi")

        self.hekimListesi = veriTabani.vt.hekimleriDon()
        self.hekimlerTablosuListele()
        self.bilgileri_cek()
        self.hekimler_tablosu.cellClicked.connect(self.tablodan_yukari_aktar)
        self.cb_yerler.currentIndexChanged.connect(self.yerSecildi)
        self.cb_aktif2.currentIndexChanged.connect(self.aktifSecildi)
        self.yeni_kaydet_butonu.clicked.connect(self.yeniDoktorEkleme)
        self.guncelle_butonu.clicked.connect(self.doktorBilgileriniGuncelle)
        self.aktif_guncelle_butonu.clicked.connect(self.doktorAktifBilgisiniGuncelle)
        self.hemsire_guncelle_butonu.clicked.connect(self.hemsireAtamaIslemi)
        self.hemsire_sec_butonu.clicked.connect(self.hemsire_secme_paneli)

    def ekraniGuncelle(self):
        self.hekimListesi = veriTabani.vt.hekimleriDon()
        self.hekimlerTablosuListele()
        # 1. Metin kutularını sıfırla
        self.adi.clear()
        self.soyadi.clear()
        self.tecr.clear()
        self.kullanici_adi.clear()
        self.parola.clear()
        self.yer.clear()
        # 2. ComboBox'ı güncel verita
        self.bilgileri_cek()

    def hekimlerTablosuListele(self):
        self.hekimler_tablosu.setRowCount(0)

        self.hekimler_tablosu.setColumnCount(9)
        self.hekimler_tablosu.setHorizontalHeaderLabels([
            "Hekim No", "Ad", "Soyad", "Tecrübe (Yıl)",
            "Kullanıcı Adı", "Parola", "Görev Yeri (ASM)",
            "Hemşire No", "Aktif Mi"
        ])

        # Sütun genişliklerini içeriğe göre otomatik ayarlar (Opsiyonel ama şık durur)
        self.hekimler_tablosu.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.ResizeToContents)

        # 5. Veritabanından gelen verileri satır satır tabloya işliyoruz
        for satir_indeksi, satir_verisi in enumerate(self.hekimListesi):
            # Arayüzde yeni bir satır açıyoruz
            self.hekimler_tablosu.insertRow(satir_indeksi)

            # O satırın içindeki hücreleri (sütunları) dolduruyoruz
            for sutun_indeksi, hucre_verisi in enumerate(satir_verisi):
                # PyQt5 tabloları sadece string (metin) kabul eder, bu yüzden veriyi str() ile çeviriyoruz
                hucre_item = QtWidgets.QTableWidgetItem(str(hucre_verisi))
                self.hekimler_tablosu.setItem(satir_indeksi, sutun_indeksi, hucre_item)

    def tablodan_yukari_aktar(self, satir, sutun):
        # 1. Tıklanan satırdaki hücreleri tek tek alıp içindeki yazıları çekiyoruz.
        # Eğer hücre boşsa hata vermemesi için "if ... else ''" ile güvenlik kalkanı koyuyoruz.

        tablo_hekim_no = self.hekimler_tablosu.item(satir, 0).text() if self.hekimler_tablosu.item(satir, 0) else ""
        tablo_ad = self.hekimler_tablosu.item(satir, 1).text() if self.hekimler_tablosu.item(satir, 1) else ""
        tablo_soyad = self.hekimler_tablosu.item(satir, 2).text() if self.hekimler_tablosu.item(satir, 2) else ""
        tablo_tecrube = self.hekimler_tablosu.item(satir, 3).text() if self.hekimler_tablosu.item(satir, 3) else ""
        tablo_kullanici_adi = self.hekimler_tablosu.item(satir, 4).text() if self.hekimler_tablosu.item(satir, 4) else ""
        tablo_parola = self.hekimler_tablosu.item(satir, 5).text() if self.hekimler_tablosu.item(satir, 5) else ""
        tablo_yer = self.hekimler_tablosu.item(satir, 6).text() if self.hekimler_tablosu.item(satir, 6) else ""
        tablo_hemsire_no = self.hekimler_tablosu.item(satir, 7).text() if self.hekimler_tablosu.item(satir, 7) else ""
        tablo_aktif = self.hekimler_tablosu.item(satir, 8).text() if self.hekimler_tablosu.item(satir, 8) else ""
        # 2. Çektiğimiz bu yazıları doğrudan yukarıdaki tasarım kutularına basıyoruz.
        self.aktif_hekim_no.setText(tablo_hekim_no)
        self.g_hekim_no.setText(tablo_hekim_no)
        self.g_adi.setText(tablo_ad)
        self.g_soyadi.setText(tablo_soyad)
        self.g_tecr.setText(tablo_tecrube)
        self.g_kullanici_adi.setText(tablo_kullanici_adi)
        self.g_parola.setText(tablo_parola)

        # --- YENİ EKLENEN KISIM: Hemşire Atama Kontrolü ---
        # Eğer hemşire_no sütunu boşsa, "None" veya "NULL" ise atama yapılabilir.
        if tablo_hemsire_no.strip() == "" or tablo_hemsire_no.strip().lower() == "none" or tablo_hemsire_no.strip().lower() == "null":
            self.hekim_hemsire_no.setText(tablo_hekim_no)
        else:
            self.hekim_hemsire_no.setText("İşlem Yapılamaz")

    def bilgileri_cek(self):
        self.cb_yerler.blockSignals(True)
        self.cb_yerler.clear()
        kayitli_yerler = veriTabani.vt.yer_adlarini_cek()
        for yer in kayitli_yerler:
            yer_kodu = yer[0]  # Arka planda saklanacak ID (Örn: 1)
            yer_ismi = yer[1]  # Ekranda görünecek metin (Örn: "Konya - Selçuklu...")

            # Metni ekranda göster, yer_kodu'nu arka planda (userData) sakla!
            self.cb_yerler.addItem(yer_ismi, yer_kodu)
        self.cb_yerler.setCurrentIndex(-1)
        self.cb_yerler.blockSignals(False)

    def yerSecildi(self):
        secilen_metin = self.cb_yerler.currentText()
        self.yer.setText(secilen_metin)

    def aktifSecildi(self):
        secilen_metin = self.cb_aktif2.currentText()
        self.aktif2.setText(secilen_metin)

    def yeniDoktorEkleme(self):
        d_adi = self.adi.text().strip()
        d_soyadi = self.soyadi.text().strip()
        d_tecrube = self.tecr.text().strip()
        d_kullanici_adi = self.kullanici_adi.text().strip()
        d_parola = self.parola.text().strip()
        d_yer = self.yer.text().strip()


        if not d_adi or not d_soyadi or not d_kullanici_adi or not d_parola or not d_yer:
            QMessageBox.warning(self, "Uyarı", "Lütfen zorunlu alanları boş bırakmayınız!")
            return

        else:
            kullanici_adi_liste = veriTabani.vt.kullanici_adiKullanildiMiKontrolu(d_kullanici_adi)
            if kullanici_adi_liste:
                # Eğer sonuç None değilse, bu kullanıcı adı veritabanında var demektir!
                QMessageBox.warning(self, "Kayıt Hatası",
                                    "Bu kullanıcı adı sistemde zaten kullanılıyor! Lütfen başka bir kullanıcı adı belirleyiniz.")
                return  # İşlemi durdur, kaydetmeye geçme

            if not d_tecrube.isdigit():
                QMessageBox.warning(self, "Uyarı", "Tecrübe alanı sadece sayılardan oluşmalıdır!")
                return

            else:
                soru = QMessageBox.question(self, "Onay Penceresi",
                                            "Bireyi nüfusuna kaydedilsin mi?",
                                            QMessageBox.Yes | QMessageBox.No,
                                            QMessageBox.No)
                if (soru == QMessageBox.Yes):
                    yer_kodu = veriTabani.vt.yerKontoluVeKaydi(d_yer)
                    veriTabani.vt.doktorEkle(d_adi, d_soyadi, d_tecrube, d_kullanici_adi, d_parola, yer_kodu)
                    QMessageBox.information(self, "Başarılı", "Yeni doktor ekleme işlemi başarıyla tamamlandı!")
                    self.ekraniGuncelle()
                else:
                    pass

    def doktorBilgileriniGuncelle(self):
        guncelle_hekim_no = self.g_hekim_no.text()
        guncelle_adi = self.g_adi.text()
        guncelle_soyadi = self.g_soyadi.text()
        guncelle_tecr = self.g_tecr.text()
        guncelle_kullanici_adi = self.g_kullanici_adi.text()
        guncelle_parola = self.g_parola.text()

        if not guncelle_adi or not guncelle_soyadi or not guncelle_kullanici_adi or not guncelle_parola or not guncelle_hekim_no:
            QMessageBox.warning(self, "Uyarı", "Lütfen zorunlu alanları boş bırakmayınız!")
            return
        elif not guncelle_tecr.isdigit():
            QMessageBox.warning(self, "Uyarı", "Tecrübe alanı sadece sayılardan oluşmalıdır!")
            return
        else:
            kullanici_adi_liste = veriTabani.vt.kullanici_adiKullanildiMiKontroluKendisiHaric(guncelle_kullanici_adi,guncelle_hekim_no)
            if kullanici_adi_liste:
                # Eğer sonuç None değilse, bu kullanıcı adı veritabanında var demektir!
                QMessageBox.warning(self, "Kayıt Hatası",
                                    "Bu kullanıcı adı sistemde zaten kullanılıyor! Lütfen başka bir kullanıcı adı belirleyiniz.")
                return  # İşlemi durdur, kaydetmeye geçme
            else:
                soru = QMessageBox.question(self, "Onay Penceresi",
                                            "Bireyi nüfusuna kaydedilsin mi?",
                                            QMessageBox.Yes | QMessageBox.No,
                                            QMessageBox.No)
                if (soru == QMessageBox.Yes):
                    veriTabani.vt.doktorGuncelle(guncelle_hekim_no,guncelle_adi,guncelle_soyadi,
                                                 guncelle_tecr,guncelle_kullanici_adi,guncelle_parola)
                    QMessageBox.information(self, "Başarılı", "Doktor bilgisini güncelleme işlemi başarıyla tamamlandı!")
                    self.ekraniGuncelle()
                else:
                    pass

    def doktorAktifBilgisiniGuncelle(self):
        a_hekim_no = self.aktif_hekim_no.text()
        a_aktif_durumu = self.aktif2.text()

        if not a_hekim_no:
            QMessageBox.warning(self, "Uyarı", "Lütfen zorunlu alanları boş bırakmayınız!")
            return
        else:
            soru = QMessageBox.question(self, "Onay Penceresi",
                                        "Bireyi nüfusuna kaydedilsin mi?",
                                        QMessageBox.Yes | QMessageBox.No,
                                        QMessageBox.No)
            if (soru == QMessageBox.Yes):
                veriTabani.vt.doktorAktiflikGuncelle(a_hekim_no,a_aktif_durumu)
                QMessageBox.information(self, "Başarılı", "Doktor aktif bilgisini güncelleme işlemi başarıyla tamamlandı!")
                self.ekraniGuncelle()
                self.aktif2.clear()

    def hemsire_secme_paneli(self):
        self.bostaki_hemsireler_paneli = admin.adminBostakiHemsireler.AdminBostakiHemsireler()
        pencere_cercevesi = self.bostaki_hemsireler_paneli.frameGeometry()
        ekran_merkezi = QDesktopWidget().availableGeometry().center()
        pencere_cercevesi.moveCenter(ekran_merkezi)
        self.bostaki_hemsireler_paneli.move(pencere_cercevesi.topLeft())
        self.bostaki_hemsireler_paneli.hemsire_secildi_sinyali.connect(self.gelen_hemsireyi_kullan)

        self.bostaki_hemsireler_paneli.show()

    def gelen_hemsireyi_kullan(self, gelen_no):
        self.hemsire_no.setText(gelen_no)

    def hemsireAtamaIslemi(self):
        hekim_no = self.hekim_hemsire_no.text().strip()
        atanacak_hemsire_no = self.hemsire_no.text().strip()

        # 1. Hekim seçilmiş mi ve işlem yapılabilir durumda mı kontrolü
        if not hekim_no or hekim_no == "İşlem Yapılamaz":
            QMessageBox.warning(self, "Uyarı", "Lütfen tablodan hemşiresi olmayan uygun bir doktor seçiniz!")
            return

        # 2. Hemşire no boş mu kontrolü
        if not atanacak_hemsire_no:
            QMessageBox.warning(self, "Uyarı", "Lütfen atanacak hemşire numarasını giriniz!")
            return

        # 3. Girilen değer sadece sayılardan (integer) mı oluşuyor kontrolü
        if not atanacak_hemsire_no.isdigit():
            QMessageBox.warning(self, "Hata",
                                "Hemşire numarası sadece sayılardan (integer) oluşmalıdır!\nLütfen harf veya boşluk kullanmayın.")
            return

        # 4. Veritabanı Kontrolleri (Var mı? Boşta mı?)
        durum = veriTabani.vt.hemsireMusaitMi(atanacak_hemsire_no)

        if durum == "YOK":
            QMessageBox.warning(self, "Kayıt Hatası",
                                "Sistemde böyle bir hemşire bulunamadı!\nAtama yapabilmek için önce hemşireyi sisteme kaydetmelisiniz.")
            return
        elif durum == "DOLU":
            QMessageBox.warning(self, "Çakışma Hatası",
                                "Bu hemşire halihazırda başka bir doktora atanmış durumda!\nLütfen boşta olan bir hemşire numarası giriniz.")
            return
        elif durum == "UYGUN":
            # 5. Onay ve Kayıt İşlemi
            soru = QMessageBox.question(self, "Atama Onayı",
                                        f"Kayıtlar doğrulandı.\n{atanacak_hemsire_no} numaralı hemşire, {hekim_no} numaralı doktora atansın mı?",
                                        QMessageBox.Yes | QMessageBox.No,
                                        QMessageBox.No)

            if soru == QMessageBox.Yes:
                veriTabani.vt.doktoraHemsireAta(hekim_no, atanacak_hemsire_no)
                QMessageBox.information(self, "Başarılı", "Hemşire atama işlemi başarıyla tamamlandı!")

                # Tabloyu tazeleyip kutuları temizliyoruz
                self.ekraniGuncelle()
                self.hekim_hemsire_no.setText("İşlem Yapılamaz")
                self.hemsire_no.clear()
