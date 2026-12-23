from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QMessageBox
from PyQt5.QtCore import pyqtSignal
import veriTabani


class HekimKisiEkle(QtWidgets.QMainWindow):
    kayit_basarili_sinyali = pyqtSignal()
    def __init__(self):
        super().__init__()
        # 1. ADIM: Qt Designer'da yaptığın tasarımı yüklüyoruz
        try:
            uic.loadUi('hekimKisiEkle.ui', self)
        except FileNotFoundError :
            print("Hata : .ui dosyası bulunamadi")
        self.uyari.setStyleSheet("color: red;")

        self.sorumluEkibiDoldur()
        self.cb_cinsiyet.currentTextChanged.connect(self.cinsiyete_gore_durum_ayarla)
        self.cb_kan.currentTextChanged.connect(self.kan_grubunu_ayarla)
        self.cb_medeni_hal.currentTextChanged.connect(self.medeni_hal.setText)

        self.kisi_durumu_butonu.clicked.connect(self.hastayaKisiDurumuEkle)
        self.kisi_durumu_eksi_butonu.clicked.connect(self.hastadanKisiDurumuCikar)

        self.iptal_butonu.clicked.connect(self.close)
        self.kaydet_butonu.clicked.connect(self.verileriVeriTabaninaGonder)

    def sorumluEkibiDoldur(self):
        self.aile_hekimi.setText(f"{veriTabani.aileHekimi.hekimAdi} {veriTabani.aileHekimi.hekimSoyadi}")
        self.hemsire.setText(f"{veriTabani.hemsire.hemsireAdi} {veriTabani.hemsire.hemsireSoyadi}")

    def cinsiyete_gore_durum_ayarla(self, secilen_cinsiyet):
        # 1. Önce kutunun içindeki eski seçenekleri tamamen temizle
        # (Bunu yapmazsak hekim Erkek ve Kadın arasında gidip geldikçe listeler birbirine eklenir)
        self.cb_kisi_durumu.clear()
        self.cinsiyet.setText(str(secilen_cinsiyet))
        # 2. Eğer ERKEK seçildiyse:
        if secilen_cinsiyet == "Erkek":
            self.cb_kisi_durumu.setEnabled(True)  # Kutuyu aç
            # Erkeklere özel durumları listeye ekle
            self.cb_kisi_durumu.addItems(["Erkek", "Bebek", "Çocuk", "65yaş"])
            self.cb_kisi_durumu.setCurrentIndex(-1)
            # 3. Eğer KADIN seçildiyse:
        elif secilen_cinsiyet == "Kadın":
            self.cb_kisi_durumu.setEnabled(True)  # Kutuyu aç
            # Kadınlara özel AHBS durumlarını (Gebe, Lohusa vb.) listeye ekle
            self.cb_kisi_durumu.addItems(["Kadın", "15-49 Kadın", "Bebek", "Çocuk", "Gebe", "Lohusa", "65yaş"])
            self.cb_kisi_durumu.setCurrentIndex(-1)
        # 4. Eğer "Cinsiyet Seç" gibi boş bir seçenek tıklandıysa kutuyu tekrar kilitle
        else:
            self.cb_kisi_durumu.setEnabled(False)

    def hastayaKisiDurumuEkle(self):
        secilen_durum = self.cb_kisi_durumu.currentText().strip()

        # 1. GÜVENLİK: Eğer hekim hiçbir şey seçmeden butona bastıysa işlemi iptal et
        if not secilen_durum:
            return

        # 2. TextEdit'in içindeki mevcut metni al ve satırlara böl
        mevcut_metin = self.kisi_durumu.toPlainText().strip()
        durumlar_listesi = mevcut_metin.split('\n')

        # 3. KESİN KONTROL: Birebir aynı kelime listede var mı?
        if secilen_durum in durumlar_listesi:
            return

        # 4. Durumu TextEdit'e alt alta fırlat
        self.kisi_durumu.append(secilen_durum)

    def hastadanKisiDurumuCikar(self):
        # 1. Kutudaki mevcut tüm yazıyı al ve boşlukları temizle
        mevcut_yazi = self.kisi_durumu.toPlainText().strip()

        # Eğer kutu zaten boşsa programın çökmemesi için işlemi anında durdur
        if not mevcut_yazi:
            return

        # 2. Yazıları alt alta ('\n') karakterinden bölüp bir Python listesine çeviriyoruz
        durumlar_listesi = mevcut_yazi.split('\n')

        # 3. Listenin en sonundaki durumu sil (pop komutu son elemanı uçurur)
        if len(durumlar_listesi) > 0:
            durumlar_listesi.pop()

        # 4. Kalan durumları tekrar alt alta birleştir ve kutuya tertemiz geri yaz
        yeni_yazi = '\n'.join(durumlar_listesi)
        self.kisi_durumu.setPlainText(yeni_yazi)

    def kan_grubunu_ayarla(self):
        # ComboBox'tan seçilen yazıyı al ve sağındaki solundaki boşlukları temizle
        kan_grubu = self.cb_kan.currentText().strip()

        # Eşitlik kontrolü için "==" kullanıyoruz
        if kan_grubu == "Tetkik Edilmedi" or kan_grubu == "":
            self.kan.clear()
        else:
            # Geçerli bir kan grubu seçildiyse, arayüzdeki kan grubunu gösteren kutuya yaz
            self.kan.setText(kan_grubu)

    def verileriVeriTabaninaGonder(self):
        hasta_tc = self.tc.text().strip()
        hasta_adi = self.ad.text().strip()
        hasta_soyadi = self.soyad.text()
        hasta_dogum_tarihi = self.dogum_tarihi.text().strip()
        hasta_cinsiyet = self.cinsiyet.text().strip()
        hasta_durumu = self.kisi_durumu.toPlainText().strip()

        if not hasta_tc or not hasta_adi or not hasta_soyadi or not hasta_dogum_tarihi or not hasta_cinsiyet or not hasta_durumu:
            # Ekrana şık bir hata penceresi fırlat
            QMessageBox.warning(self, "Eksik Bilgi",
                                "Lütfen 'Kesinlikle Doldurulması Gereken Bilgiler' kısmındaki tüm alanları doldurunuz!",
                                QMessageBox.Ok)

            # Kayıt işlemini burada anında iptal et ve alttaki veritabanı kodlarına geçme
            return
        elif len(hasta_tc) != 11 or not hasta_tc.isdigit():
            QMessageBox.warning(self, "Hatalı T.C. Kimlik",
                                "T.C. Kimlik Numarası eksik veya hatalı!\nLütfen tam 11 haneli ve sadece rakamlardan oluşan bir numara giriniz.",
                                QMessageBox.Ok)
            return
        else:#Veri Tablolarına tek tek hasta bilgilerinin işlenmesi
            soru = QMessageBox.question(self, "Onay Penceresi",
                                        "Bireyi nüfusuna kaydedilsin mi?",
                                        QMessageBox.Yes | QMessageBox.No,
                                        QMessageBox.No)
            if (soru == QMessageBox.Yes):
                self.hastalarTablosuIslemi()
                self.kisiDurumuTablosuIslemi()
                self.yakinTablosuIslemi()
                self.adresTablosuIslemi()
                self.kayit_basarili_sinyali.emit()
                self.close()
            else:
                pass


    def hastalarTablosuIslemi(self):
        hasta_tc = self.tc.text().strip()
        hasta_adi = self.ad.text().strip()
        hasta_soyadi = self.soyad.text().strip()
        hasta_telefon = self.tel.text().strip()
        hasta_dogum_tarihi = self.dogum_tarihi.text().strip()
        hasta_dogum_yeri = self.dogum_yeri.text().strip()
        hasta_cinsiyet = self.cinsiyet.text().strip()
        hasta_kan_grubu = self.kan.text().strip()
        hasta_anne_adi = self.anne_adi.text().strip()
        hasta_anne_tc = self.anne_tc.text().strip()
        hasta_baba_adi = self.baba_adi.text().strip()
        hasta_baba_tc = self.baba_tc.text().strip()
        hasta_medeni_hal = self.medeni_hal.text().strip()
        hasta_aciklama = self.aciklama.toPlainText().strip()
        hasta_adres_no = None
        hasta_hekim_no = veriTabani.aileHekimi.hekim_no
        hasta_yakin_no = None
        veriTabani.vt.hastalarTablosunaVeriKaydi(hasta_tc,hasta_adi,hasta_soyadi,hasta_telefon,
                                                 hasta_dogum_tarihi,hasta_dogum_yeri,hasta_cinsiyet,
                                                 hasta_kan_grubu,hasta_anne_adi,hasta_anne_tc,
                                                 hasta_baba_adi,hasta_baba_tc,hasta_medeni_hal,hasta_aciklama,
                                                 hasta_adres_no,hasta_hekim_no,hasta_yakin_no)

    def kisiDurumuTablosuIslemi(self):
        hasta_tc = self.tc.text().strip()
        durum_metni = self.kisi_durumu.toPlainText().strip()

        if durum_metni:
            # Alt alta yazılan yazıları listeye çevir ('\n' enter demek)
            durumlar_listesi = durum_metni.split('\n')
            veriTabani.vt.kisi_durumuTablosuVeriKaydi(hasta_tc,durumlar_listesi)


    def yakinTablosuIslemi(self):
        hasta_tc = self.tc.text().strip()
        y_adi = self.yakin_adi.text().strip()
        y_soyadi = self.yakin_soyadi.text().strip()
        y_akraba_derecesi = self.yakin_derece.text().strip()
        y_telefon = self.yakin_tel.text().strip()
        y_aciklama = self.yakin_aciklama.toPlainText().strip()
        if y_adi or y_soyadi or y_telefon:
            veriTabani.vt.yakini_guncelle(hasta_tc,y_adi,y_soyadi,y_telefon,y_akraba_derecesi,y_aciklama)

    def adresTablosuIslemi(self):
        hasta_tc = self.tc.text().strip()
        hasta_il = self.il.text().strip()
        hasta_ilce = self.ilce.text().strip()
        hasta_mahalle = self.mahalle.text().strip()
        hasta_cadde = self.cadde.text().strip()
        if hasta_il:
            veriTabani.vt.adres_guncelle(hasta_tc,hasta_il,hasta_ilce,hasta_mahalle,hasta_cadde,None,None,None)