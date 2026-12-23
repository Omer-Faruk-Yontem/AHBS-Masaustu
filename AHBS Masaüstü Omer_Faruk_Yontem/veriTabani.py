import sqlite3

from PyQt5 import QtWidgets
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QMessageBox

#658

# Hekimin Bilgilerinin tutulduğu class
class hekimBilgisi():
    def __init__(self,no = None ,ad = None ,soyad = None ,tecrube = None ,yerKodu = None ):
        self.hekim_no = no
        self.hekimAdi = ad
        self.hekimSoyadi = soyad
        self.tecrube = tecrube
        self.yerKodu = yerKodu

class hemsireBilgisi():
    def __init__(self,no = None ,ad = None ,soyad = None ,tecrube = None ,yerKodu = None ):
        self.hemsire_no = no
        self.hemsireAdi = ad
        self.hemsireSoyadi = soyad
        self.tecrube = tecrube
        self.yerKodu = yerKodu

class adminBilgisi():
    def __init__(self,no = None ,ad = None ,soyad = None ,kullanici_adi = None ,parola = None,
                 eposta = None, telefon = None):
        self.admin_no = no
        self.admin_adi = ad
        self.admin_soyadi = soyad
        self.admin_kullanici_adi = kullanici_adi
        self.admin_parola = parola
        self.admin_eposta = eposta
        self.admin_telefon = telefon


class hastaBilgisi():

    def __init__(self,kisi = None,tc = None ,ad = None ,soyad = None ,tel = None ,dogum_tarihi = None ,
                 dogum_yeri = None ,cinsiyet = None ,kan_grubu = None ,anne_adi = None ,anne_tc = None ,
                 baba_adi = None ,baba_tc = None ,medeni_hal = None ,aciklama = None ,
                 kisi_durumu_liste = None ,il = None ,ilce = None ,mahalle = None ,cadde = None , apartman_adi = None,
                 dis_kapi_no = None , ic_kapi_no = None ,aileHekimi_adi_soyadi = None ,yakin_ad = None ,
                 yakin_soyad = None ,yakin_tel = None ,yakin_akraba_derecesi = None ,yakin_aciklama = None ):

        self.kisi_no = kisi
        self.tc = tc
        self.ad = ad
        self.soyad = soyad
        self.telefon_no = tel
        self.dogum_tarihi = dogum_tarihi
        self.dogum_yeri = dogum_yeri
        self.cinsiyet = cinsiyet
        self.kan_grubu = kan_grubu
        self.anne_adi = anne_adi
        self.anne_tc = anne_tc
        self.baba_adi = baba_adi
        self.baba_tc = baba_tc
        self.medeni_hal = medeni_hal
        self.aciklama = aciklama
        self.kisi_durumu_liste = kisi_durumu_liste
        self.il = il
        self.ilce = ilce
        self.mahalle = mahalle
        self.cadde = cadde
        self.apartman_adi = apartman_adi
        self.dis_kapi_no = dis_kapi_no
        self.ic_kapi_no = ic_kapi_no
        self.aileHekimi_adi_soyadi = aileHekimi_adi_soyadi
        self.yakin_ad = yakin_ad
        self.yakin_soyad = yakin_soyad
        self.yakin_tel = yakin_tel
        self.yakin_akraba_derecesi = yakin_akraba_derecesi
        self.yakin_aciklama = yakin_aciklama

    def secili_hasta_bilgilerini_guncelle(self,kisi ,tc ,ad ,soyad ,tel ,dogum_tarihi ,
                 dogum_yeri ,cinsiyet ,kan_grubu ,anne_adi ,anne_tc ,
                 baba_adi ,baba_tc ,medeni_hal ,aciklama ,
                 kisi_durumu_liste ,il ,ilce ,mahalle ,cadde , apartman_adi,
                 dis_kapi_no , ic_kapi_no ,aileHekimi_adi_soyadi ,yakin_ad ,
                 yakin_soyad ,yakin_tel ,yakin_akraba_derecesi ,yakin_aciklama ):

        self.kisi_no = kisi
        self.tc = tc
        self.ad = ad
        self.soyad = soyad
        self.telefon_no = tel
        self.dogum_tarihi = dogum_tarihi
        self.dogum_yeri = dogum_yeri
        self.cinsiyet = cinsiyet
        self.kan_grubu = kan_grubu
        self.anne_adi = anne_adi
        self.anne_tc = anne_tc
        self.baba_adi = baba_adi
        self.baba_tc = baba_tc
        self.medeni_hal = medeni_hal
        self.aciklama = aciklama
        self.kisi_durumu_liste = kisi_durumu_liste
        self.il = il
        self.ilce = ilce
        self.mahalle = mahalle
        self.cadde = cadde
        self.apartman_adi = apartman_adi
        self.dis_kapi_no = dis_kapi_no
        self.ic_kapi_no = ic_kapi_no
        self.aileHekimi_adi_soyadi = aileHekimi_adi_soyadi
        self.yakin_ad = yakin_ad
        self.yakin_soyad = yakin_soyad
        self.yakin_tel = yakin_tel
        self.yakin_akraba_derecesi = yakin_akraba_derecesi
        self.yakin_aciklama = yakin_aciklama

    def secili_hastanin_durumu_listesini_getir(self):
        # Eğer kisi_durumu_liste boş gelirse (None ise) boş liste dön
        if not self.kisi_durumu_liste:
            return []

        sonuc_kodlari = []
        durum_listesi = self.kisi_durumu_liste.split(",")

        # Durumları bir sözlük (dictionary) içinde tutarsak kodun çok daha temiz durur
        durum_sozlugu = {
            "Erkek": 1,
            "Kadın": 2,
            "15-49 Kadın": 3,
            "Bebek": 4,
            "Çocuk": 5,
            "Lohusa": 6,
            "Gebe": 7,
            "65yaş": 8
        }

        for durum in durum_listesi:
            # Boşlukları temizleyerek sözlükte arıyoruz
            durum = durum.strip()
            if durum in durum_sozlugu:
                sonuc_kodlari.append(durum_sozlugu[durum])

        return sonuc_kodlari  # Örn: [1, 4] döner (Hem Erkek hem Bebek)

admin = adminBilgisi()
hemsire = hemsireBilgisi()
aileHekimi = hekimBilgisi()
seciliHastaBilgisi = hastaBilgisi()


class veriTabani():

    def __init__(self):
        #bağlanilacak dataBase dosyasının ismi
        self.baglantiOlustur()


# Veri tabanı bağlanma ve oluşturma

    def baglantiOlustur(self):
        #bağlanilacak dataBase dosyasının ismi
        self.baglanti = sqlite3.connect("database.db")
        self.cursor = self.baglanti.cursor()

        # 1. YER (BİRİM) TABLOSU
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS yerler (
                    yer_kodu INTEGER PRIMARY KEY AUTOINCREMENT,
                    yer_ismi TEXT NOT NULL
                )""")

        # 2. Hemşire tablosu
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS hemsireler (
                    hemsire_no INTEGER PRIMARY KEY AUTOINCREMENT,
                    ad TEXT NOT NULL, 
                    soyad TEXT NOT NULL, 
                    tecrube INTEGER, 
                    kullanici_adi TEXT UNIQUE, 
                    parola TEXT,
                    aktif_mi INTEGER DEFAULT 1
                )""")
        #hekimler
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS hekimler (
                    hekim_no INTEGER PRIMARY KEY AUTOINCREMENT,
                    ad TEXT NOT NULL, 
                    soyad TEXT NOT NULL, 
                    tecrube INTEGER, 
                    kullanici_adi TEXT UNIQUE, 
                    parola TEXT,
                    yer_kodu INTEGER NOT NULL,
                    hemsire_no INTEGER,
                    aktif_mi INTEGER DEFAULT 1, -- Sisteme yeni eklenen hekim otomatik 1 (Aktif) olur
                    FOREIGN KEY (yer_kodu) REFERENCES yerler(yer_kodu),
                    FOREIGN KEY (hemsire_no) REFERENCES hemsireler(hemsire_no)
                )""")

        # 4. ADRES TABLOSU
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS adres (
            adres_no INTEGER PRIMARY KEY AUTOINCREMENT,
            il TEXT, ilce TEXT, mahalle TEXT, cadde TEXT, 
            apartman_adi TEXT,
            dis_kapi_no TEXT, ic_kapi_no TEXT
        )""")

        # 5. HASTA YAKINI TABLOSU
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS yakin (
                    yakin_no INTEGER PRIMARY KEY AUTOINCREMENT,
                    ad TEXT NOT NULL,
                    soyad TEXT NOT NULL,
                    telefon TEXT,
                    akrabalik_derecesi TEXT,
                    aciklama TEXT
                )""")

        # 6. DURUMLAR TABLOSU (Tanımlamalar: Bebek, Gebe, 65+ vb.)
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS durumlar (
                    durum_no INTEGER PRIMARY KEY AUTOINCREMENT,
                    durum_adi TEXT NOT NULL
                )""")

        # 7. HASTALAR (KİŞİLER) TABLOSU
        # Şemana eklediğimiz anne_tc ve baba_tc alanları dahil edildi.
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS hastalar (
                    kisi_no INTEGER PRIMARY KEY AUTOINCREMENT,
                    tc_no TEXT UNIQUE NOT NULL,
                    ad TEXT NOT NULL, 
                    soyad TEXT NOT NULL, 
                    telefon TEXT, 
                    dogum_tarihi TEXT, 
                    dogum_yeri TEXT,
                    cinsiyet TEXT NOT NULL, 
                    kan_grubu TEXT, 
                    anne_adi TEXT, 
                    anne_tc TEXT,
                    baba_adi TEXT, 
                    baba_tc TEXT,
                    medeni_hal TEXT,
                    aciklama TEXT,
                    adres_no INTEGER,
                    hekim_no INTEGER,
                    yakin_no INTEGER,
                    FOREIGN KEY (adres_no) REFERENCES adres(adres_no),
                    FOREIGN KEY (hekim_no) REFERENCES hekimler(hekim_no),
                    FOREIGN KEY (yakin_no) REFERENCES yakin(yakin_no)
                )""")

        # 8. KİŞİ DURUMU TABLOSU (Köprü Tablo)
        # Bir hastanın birden fazla grupta yer alabilmesini sağlayan tablo.
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS kisi_durumu (
                    kisi_durum_no INTEGER PRIMARY KEY AUTOINCREMENT,
                    kisi_no INTEGER,
                    durum_no INTEGER,
                    FOREIGN KEY (kisi_no) REFERENCES hastalar(kisi_no) ON DELETE CASCADE,
                    FOREIGN KEY (durum_no) REFERENCES durumlar(durum_no) ON DELETE CASCADE
                )""")
        # 9. Asilar tablosu (GÜNCELLENMİŞ HALİ)
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS "asilar" (
                    "asi_no" INTEGER PRIMARY KEY AUTOINCREMENT,
                    "asi_adi" TEXT NOT NULL,
                    "tarih" TEXT,
                    "kisi_no" INTEGER,
                    "hekim_no" INTEGER,
                    "hemsire_no" INTEGER,
                    FOREIGN KEY("kisi_no") REFERENCES "hastalar"("kisi_no") ON DELETE CASCADE,
                    FOREIGN KEY("hekim_no") REFERENCES "hekimler"("hekim_no"),
                    FOREIGN KEY("hemsire_no") REFERENCES "hemsireler"("hemsire_no")
                    );""")

        # Hastanın (Kişinin) kronik hastalıklarının tablosu
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS "kronik_hastaliklar" (
                    "kronik_no"       INTEGER PRIMARY KEY AUTOINCREMENT,
                    "hastalik_adi"    TEXT NOT NULL,
                    "teshis_tarihi"   TEXT,
                    "kisi_no"         INTEGER,
                    FOREIGN KEY("kisi_no") REFERENCES "hastalar"("kisi_no") ON DELETE CASCADE
                    );""")

        #Hastananın muayene tablosu
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS "muayene" (
                            "muayene_no" INTEGER PRIMARY KEY AUTOINCREMENT,
                            "muayene_tarihi" TEXT,
                            "bulgular" TEXT,
                            "sikayet" TEXT,
                            "tani" TEXT,
                            "ilac_adi_ve_doz_miktari" TEXT,
                            "rapor_adi" TEXT,
                            "istirahat_suresi" TEXT,
                            "kisi_no" INTEGER,
                            "hekim_no" INTEGER,
                            FOREIGN KEY("kisi_no") REFERENCES "hastalar"("kisi_no") ON DELETE CASCADE,
                            FOREIGN KEY("hekim_no") REFERENCES "hekimler"("hekim_no") ON DELETE SET NULL
                            );""")
        # 15-49Kadın İzlem (Kadın İzlem Tablosu)
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS kadin_izlem (
                            kadin_izlem_no INTEGER PRIMARY KEY AUTOINCREMENT,
                            izlem_tarihi TEXT,
                            tansiyon TEXT,
                            nabiz INTEGER,
                            boy INTEGER,
                            kilo REAL,
                            sigara_durumu TEXT,
                            alkol_durumu TEXT,
                            aciklama TEXT,
                            adet_durumu TEXT,
                            yasayan_cocuk_sayisi INTEGER,
                            dusuk_sayisi INTEGER,
                            dogum_sayisi INTEGER,
                            korunma_yontemi TEXT,
                            kisi_no INTEGER,
                            FOREIGN KEY(kisi_no) REFERENCES hastalar(kisi_no)
                        );""")
        # Bebek İzlem
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS bebek_izlem (
                    bebek_izlem_no INTEGER PRIMARY KEY AUTOINCREMENT,
                    izlem_tarihi TEXT,
                    nabiz INTEGER,
                    boy REAL,
                    kilo REAL,
                    kafa_capi REAL,
                    on_fontanel TEXT,
                    arka_fontanel TEXT,
                    beslenme_durumu TEXT,
                    aciklama TEXT,
                    kisi_no INTEGER,
                    FOREIGN KEY(kisi_no) REFERENCES hastalar(kisi_no)
                )""")
        # Çocuk İzlem
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS "cocuk_izlem" (
                            "cocuk_izlem_no" INTEGER,
                            "izlem_tarihi" TEXT,
                            "tansiyon" TEXT,
                            "nabiz" TEXT,
                            "boy" TEXT,
                            "kilo" TEXT,
                            "gorme_isitme" TEXT,
                            "psikomotor_gelisim" TEXT,
                            "cocuk_istismar_durumu" TEXT,
                            "aciklama" TEXT,
                            "kisi_no" INTEGER,
                            PRIMARY KEY("cocuk_izlem_no" AUTOINCREMENT),
                            FOREIGN KEY("kisi_no") REFERENCES "kisiler"("kisi_no")
                        );""")

        # admin Tablosu
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS admin (
                            admin_no INTEGER PRIMARY KEY AUTOINCREMENT,
                            ad TEXT NOT NULL,
                            soyad TEXT NOT NULL,
                            kullanici_adi TEXT UNIQUE NOT NULL,
                            parola TEXT NOT NULL,
                            eposta TEXT,
                            telefon TEXT
                        );""")


        self.baglanti.commit()


    def hastanın_bütün_bilgileri(self,hasta_tc):
        sorgu = ("SELECT has.kisi_no, has.tc_no, has.ad, has.soyad, has.telefon, "
                 "has.dogum_tarihi, has.dogum_yeri, has.cinsiyet, has.kan_grubu, "
                 "has.anne_adi, has.anne_tc, has.baba_adi, has.baba_tc, has.medeni_hal, "
                 "has.aciklama, "
                 "GROUP_CONCAT(dur.durum_adi), "  # Kişi durumlarını liste olarak birleştirir
                 "adr.il, adr.ilce, adr.mahalle, adr.cadde,adr.apartman_adi ,adr.dis_kapi_no, adr.ic_kapi_no, "
                 "(hekim.ad || ' ' || hekim.soyad), "
                 "yak.ad, yak.soyad, yak.telefon, yak.akrabalik_derecesi, yak.aciklama "
                 "FROM hastalar has "
                 "LEFT JOIN adres adr ON has.adres_no = adr.adres_no "
                 "LEFT JOIN hekimler hekim ON has.hekim_no = hekim.hekim_no "
                 "LEFT JOIN yakin yak ON has.yakin_no = yak.yakin_no "
                 "LEFT JOIN kisi_durumu kd ON has.kisi_no = kd.kisi_no "
                 "LEFT JOIN durumlar dur ON kd.durum_no = dur.durum_no "
                 "WHERE has.tc_no = ? "
                 "GROUP BY has.kisi_no")


        try :
            self.cursor.execute(sorgu,(hasta_tc,))
            hasta_bilgileri = self.cursor.fetchone()
            if hasta_bilgileri:
                seciliHastaBilgisi.secili_hasta_bilgilerini_guncelle(*(hasta_bilgileri))
        except Exception as error:
            QMessageBox.critical(None,"Veri Tabanı Hatası","hastanın_bütün_bilgileri fonksiyonu ->"+str(error))








#Giriş Ekranının veri tabanı kodları

    def girisKontrol(self, girisEkrani):
        adi = girisEkrani.name.text().strip()
        sifresi = girisEkrani.password.text()

        # 1. DOKTOR SORGUSU (İhtiyacımız olanları sırayla seçiyoruz)
        # İndeksler -> Hekim: 0'dan 5'e | Hemşire: 6'dan 9'a
        sorgu = """
            SELECT 
                hekim.hekim_no, hekim.ad, hekim.soyad, hekim.tecrube, hekim.yer_kodu, hekim.aktif_mi,
                hemsire.hemsire_no, hemsire.ad, hemsire.soyad, hemsire.tecrube
            FROM hekimler hekim 
            LEFT JOIN hemsireler hemsire ON hekim.hemsire_no = hemsire.hemsire_no 
            WHERE hekim.kullanici_adi = ? AND hekim.parola = ?
        """

        # 2. HEMŞİRE SORGUSU (Ana tablo hemsireler olmalı ki boştaki hemşireler de girebilsin!)
        # İndeksler -> Hemşire: 0'dan 4'e | Hekim: 5'ten 9'a
        sorgu2 = """
            SELECT 
                hemsire.hemsire_no, hemsire.ad, hemsire.soyad, hemsire.tecrube, hemsire.aktif_mi,
                hekim.hekim_no, hekim.ad, hekim.soyad, hekim.tecrube, hekim.yer_kodu
            FROM hemsireler hemsire 
            LEFT JOIN hekimler hekim ON hekim.hemsire_no = hemsire.hemsire_no 
            WHERE hemsire.kullanici_adi = ? AND hemsire.parola = ?
        """

        sorgu3 = "SELECT * FROM admin WHERE kullanici_adi = ? AND parola = ?"

        try:
            self.cursor.execute(sorgu, (adi, sifresi))
            hekimListesi = self.cursor.fetchone()

            # DOKTOR BULUNAMADIYSA HEMŞİREYE BAK
            if hekimListesi is None:
                self.cursor.execute(sorgu2, (adi, sifresi))
                hemsireListesi = self.cursor.fetchone()

                # HEMŞİRE DE BULUNAMADIYSA ADMİNE BAK
                if hemsireListesi is None:
                    self.cursor.execute(sorgu3, (adi, sifresi))
                    adminListesi = self.cursor.fetchone()

                    if adminListesi:
                        admin.admin_no = adminListesi[0]
                        admin.admin_adi = adminListesi[1]
                        admin.admin_soyadi = adminListesi[2]
                        admin.admin_kullanici_adi = adminListesi[3]
                        admin.admin_parola = adminListesi[4]
                        admin.admin_eposta = adminListesi[5]
                        admin.admin_telefon = adminListesi[6]
                        return "Admin"

                # HEMŞİRE GİRİŞİ BAŞARILI
                else:
                    # Hemşire Aktiflik Kontrolü (4. İndeks)
                    if int(hemsireListesi[4]) == 0:
                        return "Aktif Değil"

                    # Hemşirenin kendi bilgileri
                    hemsire.hemsire_no = str(hemsireListesi[0])
                    hemsire.hemsireAdi = str(hemsireListesi[1])
                    hemsire.hemsireSoyadi = str(hemsireListesi[2])
                    hemsire.tecrube = str(hemsireListesi[3])

                    # Eğer hemşire bir hekime atanmışsa (Boşta değilse) hekim bilgilerini doldur
                    if hemsireListesi[5] is not None:
                        aileHekimi.hekim_no = str(hemsireListesi[5])
                        aileHekimi.hekimAdi = str(hemsireListesi[6])
                        aileHekimi.hekimSoyadi = str(hemsireListesi[7])
                        aileHekimi.tecrube = str(hemsireListesi[8])
                        aileHekimi.yerKodu = int(hemsireListesi[9])
                        hemsire.yerKodu = str(hemsireListesi[9])  # Hemşirenin yeri, hekimin yeridir
                    else:
                        # Atanmamış hemşire (Hata vermemesi için boş bırakıyoruz)
                        aileHekimi.hekim_no = ""
                        hemsire.yerKodu = ""

                    return "Hemşire"

            # DOKTOR GİRİŞİ BAŞARILI
            else:
                # Hekim Aktiflik Kontrolü (5. İndeks)
                if int(hekimListesi[5]) == 0:
                    return "Aktif Değil"

                # Hekimin Kendi Bilgileri
                aileHekimi.hekim_no = str(hekimListesi[0])
                aileHekimi.hekimAdi = str(hekimListesi[1])
                aileHekimi.hekimSoyadi = str(hekimListesi[2])
                aileHekimi.tecrube = str(hekimListesi[3])
                aileHekimi.yerKodu = int(hekimListesi[4])

                # Eğer hekimin hemşiresi varsa bilgileri doldur
                if hekimListesi[6] is not None:
                    hemsire.hemsire_no = str(hekimListesi[6])
                    hemsire.hemsireAdi = str(hekimListesi[7])
                    hemsire.hemsireSoyadi = str(hekimListesi[8])
                    hemsire.tecrube = str(hekimListesi[9])
                    hemsire.yerKodu = str(hekimListesi[4])
                else:
                    hemsire.hemsire_no = ""

                return "Doktor"

        except Exception as error:
            QMessageBox.critical(girisEkrani, "Veritabanı Hatası", "Bağlantı kurulamadı! -> " + str(error))
            return False
    def girisKontrol2(self,girisEkrani):

        adi = girisEkrani.name.text().strip()
        sifresi = girisEkrani.password.text()

        sorgu = ("select * from hekimler hekim left join hemsireler hemsire "
                 "on hekim.hemsire_no = hemsire.hemsire_no "
                 "where hekim.kullanici_adi = ? and hekim.parola = ?")
        sorgu2 = ("select * from hekimler hekim left join hemsireler hemsire "
                  "on hekim.hemsire_no = hemsire.hemsire_no "
                  "where hemsire.kullanici_adi = ? and hemsire.parola = ?")

        sorgu3 = ("select * from admin where kullanici_adi = ? and parola = ?")
        try :
            self.cursor.execute(sorgu, (adi, sifresi))
            hekimListesi =self.cursor.fetchone()

            if(hekimListesi is None):
                self.cursor.execute(sorgu2, (adi, sifresi))
                hemsireListesi = self.cursor.fetchone()
                if(hemsireListesi is None):
                    self.cursor.execute(sorgu3, (adi, sifresi))
                    adminListesi = self.cursor.fetchone()
                    if(adminListesi):
                        admin.admin_no = adminListesi[0]
                        admin.admin_adi = adminListesi[1]
                        admin.admin_soyadi = adminListesi[2]
                        admin.admin_kullanici_adi = adminListesi[3]
                        admin.admin_parola = adminListesi[4]
                        admin.admin_eposta = adminListesi[5]
                        admin.admin_telefon = adminListesi[6]
                        return "Admin"
                else:
                    if (int(hemsireListesi[14]) == 0):
                        return "Aktif Değil"
                    aileHekimi.hekim_no = str(hemsireListesi[0])
                    aileHekimi.hekimAdi = str(hemsireListesi[1])
                    aileHekimi.hekimSoyadi = str(hemsireListesi[2])
                    aileHekimi.tecrube = str(hemsireListesi[3])
                    aileHekimi.yerKodu = int(hemsireListesi[6])
                    hemsire.hemsire_no = str(hemsireListesi[9])
                    hemsire.hemsireAdi = str(hemsireListesi[10])
                    hemsire.hemsireSoyadi = str(hemsireListesi[11])
                    hemsire.tecrube = str(hemsireListesi[12])
                    hemsire.yerKodu = str(hemsireListesi[6])
                    return "Hemşire"
            else:
                aileHekimi.hekim_no = str(hekimListesi[0])
                aileHekimi.hekimAdi = str(hekimListesi[1])
                aileHekimi.hekimSoyadi = str(hekimListesi[2])
                aileHekimi.tecrube  = str(hekimListesi[3])
                aileHekimi.yerKodu = int(hekimListesi[6])
                hemsire.hemsire_no = str(hekimListesi[8])
                hemsire.hemsireAdi = str(hekimListesi[9])
                hemsire.hemsireSoyadi = str(hekimListesi[10])
                hemsire.tecrube = str(hekimListesi[11])
                hemsire.yerKodu = str(hekimListesi[6])
                if (int(hekimListesi[8])== 0):
                    return "Aktif Değil"
                #print(hekimListesi)
                return "Doktor"


        except Exception as error:
            QMessageBox.critical(girisEkrani, "Veritabanı Hatası", "Bağlantı kurulamadı! -> "+str(error))
            return False




# Ana Ekranın veri tabanı kodları********************************************************************************


    # Tüm herkesin hastalarını listeler (karışık bir şekilde) (ana ekran açılışında devreye girer)
    def anaEkran_tümHastalariListele(self,anaEkran):
        tablo_basliklari = ["T.C. Kimlik No","Adı","Soyadı","Telefon Numarası","Doğum Tarihi","Doğum Yeri",
                            "Cinsiyet","Kan Grubu","Anne Adı","Anne T.C.","Baba Adı","Baba T.C.",
                            "Medeni Hal","Aile Hekimi"]
        anaEkran.table.clear()
        anaEkran.table.setColumnCount(len(tablo_basliklari))
        anaEkran.table.setHorizontalHeaderLabels(tablo_basliklari)

        sorgu = ("select has.tc_no,has.ad,has.soyad,has.telefon,has.dogum_tarihi,has.dogum_yeri,"
                 "has.cinsiyet,has.kan_grubu,has.anne_adi,has.anne_tc,has.baba_adi,has.baba_tc,"
                 "has.medeni_hal,(hekimler.ad || ' ' || hekimler.soyad) from hastalar has "
                 "inner join hekimler on has.hekim_no  = hekimler.hekim_no where hekimler.yer_kodu = ?")
        try:
            self.cursor.execute(sorgu,(aileHekimi.yerKodu,))
            hastalar = self.cursor.fetchall()
        except Exception as e:
            print(e)

        anaEkran.table.setRowCount(len(hastalar))

        for satirIndex,satirListesi in enumerate(hastalar):
            for sutunIndex,eleman in enumerate(satirListesi):
                item =QtWidgets.QTableWidgetItem(str(eleman))
                item.setTextAlignment(Qt.AlignCenter)
                anaEkran.table.setItem(satirIndex,sutunIndex,item)

    # Ana kişi listesindeki bilgileri döner ( ŞU ANLIK KULLANILMIYOR)
    def kisiListesi_Bilgileri(self):

        sorgu = ("select has.tc_no,has.ad,has.soyad,has.telefon,has.dogum_tarihi,has.dogum_yeri,"
                 "has.cinsiyet,has.kan_grubu,has.anne_adi,has.anne_tc,has.baba_adi,has.baba_tc,has.medeni_hal,"
                 "(hekimler.ad || ' ' || hekimler.soyad) from hastalar has "
                 "inner join hekimler on has.hekim_no  = hekimler.hekim_no where hekimler.yer_kodu = ?")

        try:
            self.cursor.execute(sorgu,(aileHekimi.yerKodu,))
            liste = self.cursor.fetchall()
            return liste
        except Exception as  error:
            QMessageBox.critical(None,"Veri Tabanı Hatası","Hastaların bilgisini çekme işlemi (kisiListesi_Bilgileri fonksiyonu)")

    #Parametre olarak gelen TC numarası ile o kişinin bilgilerini döndürür
    def tc_ile_kisi_bilgileri(self,tc):

        sorgu = "select * from hastalar where tc_no = ?"

        try:
            self.cursor.execute(sorgu,(tc,))
            kisiBilgileri = self.cursor.fetchone()
            return kisiBilgileri
        except Exception as error:
            print("Hata tc ile kisi bilgilerinin veri tabanından alırken")

    # Arama Butonunun Kodları ; kritirlere göre listeyi döndürür
    def aramaButonu_kisiListesi(self,arama_cubugu,filtreleme,sorgu2,sorgu3):

        arama_cubugu = arama_cubugu.strip()
        arama_cubugu = f"{arama_cubugu}%"

        if (filtreleme == "Tüm Hastalar"):

            sorgu = ("select has.tc_no,has.ad,has.soyad,has.telefon,has.dogum_tarihi,has.dogum_yeri,"
                     "has.cinsiyet,has.kan_grubu,has.anne_adi,has.anne_tc,has.baba_adi,has.baba_tc,"
                     "has.medeni_hal,"
                     "(hekimler.ad || ' ' || hekimler.soyad) from hastalar has "
                     "inner join hekimler on has.hekim_no  = hekimler.hekim_no "
                     )
            sorgu += sorgu2
            sorgu += ("where hekimler.yer_Kodu = ?"
                      " and (has.tc_no LIKE ? OR has.ad LIKE ? OR has.soyad LIKE ? OR"
                      " (has.ad|| ' ' ||has.soyad) LIKE ? ) "
                     )
            sorgu += sorgu3

            try:
                self.cursor.execute(sorgu,(aileHekimi.yerKodu,arama_cubugu,arama_cubugu,arama_cubugu,arama_cubugu))
                liste = self.cursor.fetchall()

                if(liste is None):
                    return []
                else:
                    return liste

            except Exception as error:
                QMessageBox.critical(None , "Veri Tabanı Hatası", "Hasta araması yaparken (tüm hastalar) ->"+str(error))


        elif (filtreleme == "Sadece Benim Hastalarım"):
            sorgu = ("select has.tc_no,has.ad,has.soyad,has.telefon,has.dogum_tarihi,has.dogum_yeri,"
                     "has.cinsiyet,has.kan_grubu,has.anne_adi,has.anne_tc,has.baba_adi,has.baba_tc,"
                     "has.medeni_hal,"
                     "(hekimler.ad || ' ' || hekimler.soyad) from hastalar has "
                     "inner join hekimler on has.hekim_no  = hekimler.hekim_no "
                     )
            sorgu += sorgu2
            sorgu += ("where hekimler.hekim_no  = ?"
                      " and (has.tc_no LIKE ? OR has.ad LIKE ? OR has.soyad LIKE ? OR"
                      " (has.ad|| ' ' ||has.soyad) LIKE ? ) "
                     )
            sorgu += sorgu3

            try:
                self.cursor.execute(sorgu,(aileHekimi.hekim_no,arama_cubugu,arama_cubugu,arama_cubugu,arama_cubugu))
                liste = self.cursor.fetchall()
                return liste

            except Exception as error:
                QMessageBox.critical(None , "Veri Tabanı Hatası", "Hasta araması yaparken (hekimin hastaları) ->"+str(error))

    # Temizle butonunun seçili listeye göre temizleme işlemi yapar
    def temizleButonu_kisiListesi(self,sorgu2,sorgu3):
        sorgu = ("select has.tc_no,has.ad,has.soyad,has.telefon,has.dogum_tarihi,has.dogum_yeri,"
                 "has.cinsiyet,has.kan_grubu,has.anne_adi,has.anne_tc,has.baba_adi,has.baba_tc,"
                 "has.medeni_hal,"
                 "(hekimler.ad || ' ' || hekimler.soyad) from hastalar has "
                 "inner join hekimler on has.hekim_no  = hekimler.hekim_no "
                 )
        sorgu += sorgu2
        sorgu += ("where hekimler.yer_kodu = ?")
        sorgu += sorgu3

        try:
            self.cursor.execute(sorgu,(aileHekimi.yerKodu,))
            liste = self.cursor.fetchall()
            return liste
        except Exception as error:
            QMessageBox.critical(None,"Veri Tabanı Hatası","temizleButonu_kisiListesi fonksiyonu"+str(error))

    # kendi kriterlerin ile hasta sorgulama (veri yapısının inner join ve where komutları ile) (esnek)
    def kriter_ile_hastaları_listele(self,ilave_sorgu,kriter):

        sorgu = ("select has.tc_no,has.ad,has.soyad,has.telefon,has.dogum_tarihi,has.dogum_yeri,"
                 "has.cinsiyet,has.kan_grubu,has.anne_adi,has.anne_tc,has.baba_adi,has.baba_tc,"
                 "has.medeni_hal,"
                 "(hekimler.ad || ' ' || hekimler.soyad) from hastalar has "
                 "inner join hekimler on has.hekim_no  = hekimler.hekim_no ")

        sorgu += str(ilave_sorgu)
        sorgu += "where hekimler.yer_kodu = ? "
        sorgu += str(kriter)

        try:
            self.cursor.execute(sorgu,(aileHekimi.yerKodu,))
            liste = self.cursor.fetchall()
            return liste
        except Exception as error:
            QMessageBox.critical(None,"Veri Tabanı Hatası","kriter_ile_hastaları_listele fonksiyonu ->"+str(error))

#************************************************************************************************************


# ETF Karti veri tabanı kodları**************************************************************************************************

    # ETF Kartında aynı hanedeki kişileri tabloya listeler
    def ayni_hane_listesi(self,il,ilce,mahalle,cadde,apartman_adi,dis_kapi,ic_kapi):

        sorgu = ("select h.tc_no , h.ad , h.soyad , h.telefon , h.cinsiyet , h.kan_grubu , h.medeni_hal "
                 " from hastalar h "
                 "inner join adres a on h.adres_no = a.adres_no "
                 "where a.il = ? and a.ilce = ? and a.mahalle = ? and a.cadde = ? and a.apartman_adi = ? and "
                 "a.dis_kapi_no = ? and a.ic_kapi_no = ?")

        try:
            self.cursor.execute(sorgu,(il,ilce,mahalle,cadde,apartman_adi,dis_kapi,ic_kapi));
            liste = self.cursor.fetchall()
            return liste
        except Exception as error:
            QMessageBox.critical(None,"Veri Tabanı Hatası","ayni_hane_listesi fonksiyonu ->"+str(error))
    # AdresDeğiştirmePanelinde veritabanı bilgilerini güncellemek için kullanılan fonksiyon (update adres)

    def adres_guncelle(self,tc,il,ilce,mahalle,cadde,apartman,dis_kapi,ic_kapi):

        sorgu = ("select * from adres where il = ? and ilce = ? and mahalle = ? and cadde = ? and "
                 "apartman_adi = ? and dis_kapi_no = ? and ic_kapi_no = ?")
        self.cursor.execute(sorgu,(il,ilce,mahalle,cadde,apartman,dis_kapi,ic_kapi))
        adresKontrol = self.cursor.fetchone()

        if(adresKontrol is None):

            sorgu_adresEkleme = ("insert into adres (il, ilce, mahalle, cadde, apartman_adi, dis_kapi_no, ic_kapi_no)"
                                 "values  (?,?,?,?,?,?,?)")
            self.cursor.execute(sorgu_adresEkleme,(il,ilce,mahalle,cadde,apartman,dis_kapi,ic_kapi))

            yeni_adres_no = self.cursor.lastrowid

            sorgu_adres_no_guncelle = "UPDATE hastalar SET adres_no = ? where hastalar.tc_no = ?"
            self.cursor.execute(sorgu_adres_no_guncelle,(yeni_adres_no,tc))
            self.baglanti.commit()
        else:
            sorgu = "update hastalar set adres_no = ? where tc_no = ?"
            self.cursor.execute(sorgu,(adresKontrol[0],tc))
            self.baglanti.commit()
#************************************************************************************************************

# Kişi Kartı ************************************************************************************************************

    def yakini_guncelle(self, tc, yeni_ad, yeni_soyad, yeni_tel, yeni_derece, yeni_not):
        try:
            # 1. Mevcut yakının IDsini yedekle (Silme kontrolü için)
            self.cursor.execute("SELECT yakin_no FROM hastalar WHERE tc_no = ?", (tc,))
            eski_yakin_no = self.cursor.fetchone()[0]

            # 2. AYNI VERİ VAR MI KONTROL ET (Gereksiz eklemeyi önleyen kısım)
            sorgu_kontrol = ("SELECT yakin_no FROM yakin WHERE ad=? AND soyad=? AND "
                             "telefon=? AND akrabalik_derecesi=? AND aciklama=?")
            self.cursor.execute(sorgu_kontrol, (yeni_ad, yeni_soyad, yeni_tel, yeni_derece, yeni_not))
            mevcut_yakin = self.cursor.fetchone()

            if mevcut_yakin is None:
                # Veri yoksa yeni yakını ekle
                sorgu_ekle = ("INSERT INTO yakin (ad, soyad, telefon, akrabalik_derecesi, aciklama) "
                              "VALUES (?, ?, ?, ?, ?)")
                self.cursor.execute(sorgu_ekle, (yeni_ad, yeni_soyad, yeni_tel, yeni_derece, yeni_not))
                hedef_yakin_no = self.cursor.lastrowid
            else:
                # Veri zaten varsa, olanın IDsini kullan
                hedef_yakin_no = mevcut_yakin[0]

            # 3. Hastayı (yeni veya mevcut) yakına bağla
            # Eğer zaten o yakına bağlıysa UPDATE hiçbir şeyi değiştirmez ama çalışır
            self.cursor.execute("UPDATE hastalar SET yakin_no = ? WHERE tc_no = ?", (hedef_yakin_no, tc))

            # 4. TEMİZLİK: Eski yakını başka kullanan var mı?
            # Sadece hedef_yakin_no ile eski_yakin_no FARKLIYSA temizlik yapmalıyız
            if hedef_yakin_no != eski_yakin_no:
                self.cursor.execute("SELECT COUNT(*) FROM hastalar WHERE yakin_no = ?", (eski_yakin_no,))
                kullanan_sayisi = self.cursor.fetchone()[0]

                if kullanan_sayisi == 0:
                    self.cursor.execute("DELETE FROM yakin WHERE yakin_no = ?", (eski_yakin_no,))
            self.baglanti.commit()
            return True

        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", f"yakini_guncelle hatası: {str(error)}")
            return False
# ************************************************************************************************************

# hekimAsiEkle Paneli
    #Doktor hastaya aşı yapması
    def asi_ekle(self,asi_adi,asi_tarih,kisi_no):
        sorgu = "insert into asilar (asi_adi, tarih, kisi_no, hekim_no) values (?,?,?,?)"

        try:
            self.cursor.execute(sorgu,(asi_adi,asi_tarih,kisi_no,aileHekimi.hekim_no))
            self.baglanti.commit()
        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "asi_ekle fonksiyonu ->" + str(error))

    #Doktor hastaya aşı yapması
    def asi_ekle_hemsire(self,asi_adi,asi_tarih,kisi_no):
        sorgu = "insert into asilar (asi_adi, tarih, kisi_no, hemsire_no) values (?,?,?,?)"

        try:
            self.cursor.execute(sorgu,(asi_adi,asi_tarih,kisi_no,hemsire.hemsire_no))
            self.baglanti.commit()
        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "asi_ekle fonksiyonu ->" + str(error))

# hekimAsiKarti Paneli
    #Hastanın geçmiş muayenelerini liste olarak döndüren fonksiyon
    def hastanın_asi_gecmisi2(self,kisi_no):
        sorgu = ("select a.asi_no, a.asi_adi , a.tarih , (h.ad || ' ' || h.soyad),"
                 "(hems.ad || ' ' || hems.soyad) "
                 "from asilar a inner join hekimler h "
                 "on a.hekim_no = h.hekim_no "
                 "inner join hemsireler hems on hems.hemsire_no = a.hemsire_no "
                 "where a.kisi_no = ? order by a.tarih desc")

        try :
            self.cursor.execute(sorgu,(kisi_no,))
            liste =self.cursor.fetchall()
            return liste
        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "hastanın_asi_gecmisi fonksiyonu ->" + str(error))

    def hastanın_asi_gecmisi(self, kisi_no):
        # INNER JOIN yerine LEFT JOIN kullanarak boş (NULL) verilerin de gelmesini sağlıyoruz
        sorgu = ("SELECT a.asi_no, a.asi_adi, a.tarih, "
                 "(h.ad || ' ' || h.soyad), "
                 "(hems.ad || ' ' || hems.soyad) "
                 "FROM asilar a "
                 "LEFT JOIN hekimler h ON a.hekim_no = h.hekim_no "
                 "LEFT JOIN hemsireler hems ON hems.hemsire_no = a.hemsire_no "
                 "WHERE a.kisi_no = ? ORDER BY a.tarih DESC")

        try:
            self.cursor.execute(sorgu, (kisi_no,))
            liste = self.cursor.fetchall()
            return liste
        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "hastanın_asi_gecmisi fonksiyonu ->" + str(error))

# hekimKronikHastalikEkle Paneli
    # kronik_hastalıklar tablosuna veri ekleme ya da güncelleme
    def kronik_hastalik_ekle(self,kronik_hastaliklar,guncellenme_tarih,kisi_no):
        sorgu = "select kronik_no from kronik_hastaliklar where kisi_no = ? "
        hastalik_metni = "\n".join(kronik_hastaliklar)
        try:
            self.cursor.execute(sorgu,(kisi_no,))
            listedeki_id = self.cursor.fetchone()

            if(listedeki_id == None):
                sorgu2 = "insert into kronik_hastaliklar (hastalik_adi,teshis_tarihi,kisi_no) values (?,?,?)"
                self.cursor.execute(sorgu2,(hastalik_metni,guncellenme_tarih,kisi_no))
            else:
                sorgu_update = "UPDATE kronik_hastaliklar SET hastalik_adi = ? , teshis_tarihi = ?  WHERE kronik_no = ?"
                self.cursor.execute(sorgu_update, (hastalik_metni,guncellenme_tarih, listedeki_id[0]))


            self.baglanti.commit()

        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "kronik_hastalik_ekle ->" + str(error))

    def kronik_hastalıklar_listesi(self,kisi_no):
        sorgu = "select * from kronik_hastaliklar where kisi_no = ? "

        try:
            self.cursor.execute(sorgu,(kisi_no,))
            liste = self.cursor.fetchone()
            return liste
        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "kronik_hastalıklar_listesi fonksiyonu ->" + str(error))

# hekimMuayeneEkrani
    def hastanınMuayeneBilgileri(self,kisi_no):
        sorgu = "select * from muayene where kisi_no = ? order by muayene_tarihi desc"

        try:
            self.cursor.execute(sorgu,(kisi_no,))
            liste = self.cursor.fetchall()
            return liste
        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "hastanınMuayeneBilgileri fonksiyonu ->" + str(error))

# hekimMuayeneAc
    def muayeneVeriTabaniKaydi(self,tarih,bulgular,sikayet,tanilar,ilac,rapor,r_sure,kisi_no):
        sorgu = ("insert into muayene (muayene_tarihi,bulgular,sikayet,tani,ilac_adi_ve_doz_miktari,rapor_adi,istirahat_suresi,"
                 "kisi_no,hekim_no) values (?,?,?,?,?,?,?,?,?)")

        try:
            self.cursor.execute(sorgu,(tarih,bulgular,sikayet,tanilar,ilac,rapor,r_sure,kisi_no,aileHekimi.hekim_no))
            self.baglanti.commit()
        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "muayeneVeriTabaniKaydi fonksiyonu ->" + str(error))

# hekimKisiEkle

    def hastalarTablosunaVeriKaydi(self,tc,ad,soyad,telefon,dogum_tarihi,dogum_yeri,cinsiyet,kan_grubu,
                                   anne_adi,anne_tc,baba_adi,baba_tc,medeni_hal,aciklama,adres_no,hekim_no,
                                   yakin_no):
        sorgu = """INSERT INTO hastalar (tc_no, ad, soyad , telefon , dogum_tarihi, dogum_yeri,
                cinsiyet, kan_grubu , anne_adi , anne_tc , baba_adi ,baba_tc ,medeni_hal ,aciklama,
                adres_no , hekim_no , yakin_no)  VALUES (?, ?, ?, ?, ?, ?, ?,?,?,?,?,?,?,?,?,?,?)"""

        try:
            self.cursor.execute(sorgu,(tc,ad,soyad,telefon,dogum_tarihi,dogum_yeri,cinsiyet,kan_grubu,
                                   anne_adi,anne_tc,baba_adi,baba_tc,medeni_hal,aciklama,adres_no,hekim_no,
                                   yakin_no))
            self.baglanti.commit()
        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "hastalarTablosunaVeriKaydı fonksiyonu ->" + str(error))

    def kisi_durumuTablosuVeriKaydi(self, tc, durumlar_listesi):
        try:
            # 1. T.C. numarası ile hastanın 'kisi_no' (ID) değerini bul
            self.cursor.execute("SELECT kisi_no FROM hastalar WHERE tc_no = ?", (tc,))
            sonuc_kisi = self.cursor.fetchone()

            # Eğer bu T.C.'ye ait hasta bulunamazsa işlemi iptal et
            if not sonuc_kisi:
                return False

            kisi_no = sonuc_kisi[0]

            # 2. TEMİZLİK: Güncelleme ihtimaline karşı eski durumları sil
            self.cursor.execute("DELETE FROM kisi_durumu WHERE kisi_no = ?", (kisi_no,))

            # 3. DÖNGÜ: Her bir durum kelimesini veritabanına ekle
            for durum_adi in durumlar_listesi:
                if not durum_adi.strip():
                    continue

                # A) Bu kelimenin 'durumlar' tablosundaki 'durum_no'sunu bul
                self.cursor.execute("SELECT durum_no FROM durumlar WHERE durum_adi = ?", (durum_adi.strip(),))
                sonuc_durum = self.cursor.fetchone()

                if sonuc_durum:
                    durum_no = sonuc_durum[0]
                    # B) Bulunan ID'yi ve kisi_no'yu ilişki tablosuna (kisi_durumu) ekle
                    self.cursor.execute("INSERT INTO kisi_durumu (kisi_no, durum_no) VALUES (?, ?)",
                                        (kisi_no, durum_no))

            self.baglanti.commit()
            return True
        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "kisi_durumuTablosuVeriKaydi fonksiyonu ->" + str(error))

# hemsireKadinIzlem
    def KadinIzlemBilgileri(self,kisi_no):
        sorgu = ("select ki.izlem_tarihi, ki.tansiyon, ki.nabiz, ki.boy, ki.kilo, ki.sigara_durumu,"
                 "ki.alkol_durumu, ki.aciklama, ki.adet_durumu ,ki.yasayan_cocuk_sayisi, ki.dusuk_sayisi,"
                 "ki.dogum_sayisi, ki.korunma_yontemi from kadin_izlem ki "
                 "where kisi_no = ? order by izlem_tarihi desc")

        try:
            self.cursor.execute(sorgu,(kisi_no,))
            liste = self.cursor.fetchall()
            return liste
        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "KadinIzlemBilgileri fonksiyonu ->" + str(error))

# hemsireYeniKadinIzlem
    def kadinIzlemVeriTabaniKaydi(self,tarih,tansiyon,nabiz,boy,kilo,sigara_durumu,alkol_durumu,aciklama,
                            adet_durumu,yasayan_cocuk_sayisi,dusuk_sayisi,dogum_sayisi,korunma_yontemi,kisi_no):
        sorgu = """INSERT INTO kadin_izlem (izlem_tarihi, tansiyon, nabiz, boy, kilo, 
                    sigara_durumu, alkol_durumu, aciklama, adet_durumu, 
                    yasayan_cocuk_sayisi, dusuk_sayisi, dogum_sayisi, korunma_yontemi,kisi_no
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)"""

        try:
            self.cursor.execute(sorgu,(tarih,tansiyon,nabiz,boy,kilo,sigara_durumu,alkol_durumu,
                                       aciklama,adet_durumu,yasayan_cocuk_sayisi,dusuk_sayisi,dogum_sayisi,
                                       korunma_yontemi,kisi_no))
            self.baglanti.commit()
        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "KadinIzlemBilgileri fonksiyonu ->" + str(error))

# bebekIzlem
    def bebekIzlemleriDon(self, kisi_no):
        try:
            # İhtiyacımız olan sütunları sırayla çekiyoruz. Tarihe göre eskiden yeniye sıralıyoruz.
            sorgu = """SELECT izlem_tarihi, nabiz, boy, kilo, kafa_capi, 
                              on_fontanel, arka_fontanel, beslenme_durumu, aciklama 
                       FROM bebek_izlem 
                       WHERE kisi_no = ? 
                       ORDER BY izlem_tarihi DESC"""

            self.cursor.execute(sorgu, (kisi_no,))
            return self.cursor.fetchall()

        except Exception as error:
            QMessageBox.critical(None, "Veritabanı Hatası", "bebekIzlemleriDon fonksiyonu -> " + str(error))
            return []
# hemsireYeniBebekIzlem
    def bebekIzlemVeriTabaniKaydi(self, izlem_tarihi, nabiz, boy, kilo, kafa_capi, on_fontanel, arka_fontanel, beslenme,
                                  aciklama, kisi_no):
        try:
            sorgu = """INSERT INTO bebek_izlem 
                       (izlem_tarihi, nabiz, boy, kilo, kafa_capi, on_fontanel, arka_fontanel, beslenme_durumu, aciklama, kisi_no) 
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)"""

            self.cursor.execute(sorgu, (
            izlem_tarihi, nabiz, boy, kilo, kafa_capi, on_fontanel, arka_fontanel, beslenme, aciklama, kisi_no))
            self.baglanti.commit()

        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "bebekIzlemVeriTabaniKaydi fonksiyonu ->" + str(error))

# hemsireCocukIzlem
    def cocukIzlemleriDon(self, kisi_no):
        try:
            # Sütunları tam olarak arayüzdeki tablo başlıkları sırasına göre çekiyoruz
            sorgu = """SELECT izlem_tarihi, tansiyon, nabiz, boy, kilo, 
                              gorme_isitme, psikomotor_gelisim, cocuk_istismar_durumu, aciklama 
                       FROM cocuk_izlem 
                       WHERE kisi_no = ? 
                       ORDER BY izlem_tarihi DESC"""

            self.cursor.execute(sorgu, (kisi_no,))
            return self.cursor.fetchall()

        except Exception as error:
            QMessageBox.critical(None, "Veritabanı Hatası", "cocukIzlemleriDon fonksiyonu -> " + str(error))
            return []

# hemsireYeniCocukIzlem
    def yeniCocukIzlemEkle(self, izlem_tarihi, tansiyon, nabiz, boy, kilo, gorme_isitme, psikomotor, istismar, aciklama,
                           kisi_no):
        try:
            sorgu = """INSERT INTO cocuk_izlem 
                       (izlem_tarihi, tansiyon, nabiz, boy, kilo, gorme_isitme, psikomotor_gelisim, cocuk_istismar_durumu, aciklama, kisi_no) 
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)"""

            self.cursor.execute(sorgu, (
            izlem_tarihi, tansiyon, nabiz, boy, kilo, gorme_isitme, psikomotor, istismar, aciklama, kisi_no))
            self.baglanti.commit()
            return True

        except Exception as error:
            QMessageBox.critical(None, "Veritabanı Hatası", "cocukIzlemleriDon fonksiyonu -> " + str(error))
            return []

# hemsireLohusaIzlem
    def lohusaIzlemleriDon(self, kisi_no):
        sorgu = """SELECT izlem_tarihi, tansiyon, nabiz, ates, kan_uyusmazligi, 
                          kanama_durumu, psikolojik_durum, emzirme_durumu, 
                          lohusa_istismar_durumu, aciklama 
                   FROM lohusa_izlem 
                   WHERE kisi_no = ? 
                   ORDER BY izlem_tarihi DESC"""
        try:
            self.cursor.execute(sorgu, (kisi_no,))
            return self.cursor.fetchall()
        except Exception as error:
            QMessageBox.critical(None, "Veritabanı Hatası", "lohusaIzlemleriDon fonksiyonu -> " + str(error))
            return []

# hemsireYeniLohusaIzlem
    def yeniLohusaIzlemEkle(self, izlem_tarihi, tansiyon, nabiz, ates, kan_uyusmazligi,
                            kanama_durumu, psikolojik_durum, emzirme_durumu,
                            lohusa_istismar_durumu, aciklama, kisi_no, hemsire_no):
        try:
            sorgu = """INSERT INTO lohusa_izlem 
                       (izlem_tarihi, tansiyon, nabiz, ates, kan_uyusmazligi, 
                        kanama_durumu, psikolojik_durum, emzirme_durumu, 
                        lohusa_istismar_durumu, aciklama, kisi_no, hemsire_no) 
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)"""

            self.cursor.execute(sorgu, (
                izlem_tarihi, tansiyon, nabiz, ates, kan_uyusmazligi,
                kanama_durumu, psikolojik_durum, emzirme_durumu,
                lohusa_istismar_durumu, aciklama, kisi_no, hemsire_no
            ))
            self.baglanti.commit()
            return True

        except Exception as error:
            # Hata mesajını düzgün bir şekilde gösteriyoruz
            QMessageBox.critical(None, "Veritabanı Hatası", "yeniLohusaIzlemEkle fonksiyonu -> " + str(error))
            return False

# hemsireGebeIzlem
    def gebeIzlemleriDon(self, kisi_no):
        sorgu = """
            SELECT izlem_tarihi, tansiyon, nabiz, ates, kilo, 
                   kanama_durumu, agri_durumu, odem_durumu, 
                   cocuk_kalp_sesi, demir_vitamini, aciklama 
            FROM gebe_izlem 
            WHERE kisi_no = ? 
            ORDER BY izlem_tarihi DESC
        """
        try:
            self.cursor.execute(sorgu, (kisi_no,))
            # Hastanın tüm izlemlerini çekeceğimiz için fetchall() kullanıyoruz
            liste = self.cursor.fetchall()
            return liste
        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "gebeIzlemleriDon fonksiyonu -> " + str(error))
            return []

    def yeniGebeIzlemEkle(self, tarih, tansiyon, nabiz, ates, kilo, kanama, agri, odem, cks, demir, aciklama, kisi_no,
                          hemsire_no):
        sorgu = """
            INSERT INTO gebe_izlem (
                izlem_tarihi, tansiyon, nabiz, ates, kilo, 
                kanama_durumu, agri_durumu, odem_durumu, 
                cocuk_kalp_sesi, demir_vitamini, aciklama, 
                kisi_no, hemsire_no
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        try:
            self.cursor.execute(sorgu, (
                tarih, tansiyon, nabiz, ates, kilo,
                kanama, agri, odem, cks, demir, aciklama,
                kisi_no, hemsire_no
            ))
            self.baglanti.commit()
            return True
        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "yeniGebeIzlemEkle fonksiyonu -> " + str(error))
            return False

    # adminDoktorPaneli

    def hekimleriDon(self):
        # 2. INNER JOIN kullanarak yer_kodu yerine yer_ismi'ni çeken harika SQL sorgumuz
        # "h" harfi hekimler, "y" harfi yerler tablosunu temsil eden kısaltmalardır.
        sorgu = """
                SELECT 
                    h.hekim_no, 
                    h.ad, 
                    h.soyad, 
                    h.tecrube, 
                    h.kullanici_adi, 
                    h.parola, 
                    y.yer_ismi, 
                    h.hemsire_no,
                    h.aktif_mi
                FROM hekimler h
                INNER JOIN yerler y ON h.yer_kodu = y.yer_kodu
            """

        try:
            # 3. Sorguyu çalıştırıp verileri çekiyoruz
            self.cursor.execute(sorgu)
            doktorlar_listesi = self.cursor.fetchall()
            return doktorlar_listesi
        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "hekimleriDon fonksiyonu ->" + str(error))

    #kullanici_adi herhangi bir tabloda kullanılıyor mu
    def kullanici_adiKullanildiMiKontrolu(self,girilen_kullanici_adi):
        sorgu = """
                SELECT kullanici_adi FROM admin WHERE kullanici_adi = ?
                UNION
                SELECT kullanici_adi FROM hekimler WHERE kullanici_adi = ?
                UNION
                SELECT kullanici_adi FROM hemsireler WHERE kullanici_adi = ?
            """
        try:
            # Soru işaretleri için kullanıcı adını 3 kez gönderiyoruz
            self.cursor.execute(sorgu, (girilen_kullanici_adi, girilen_kullanici_adi, girilen_kullanici_adi))

            # 3. Sonucu alıyoruz
            eslesen_kayit = self.cursor.fetchone()
            return eslesen_kayit
        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "kullanici_adiKullanildiMiKontrolu fonksiyonu ->" + str(error))

    def kullanici_adiKullanildiMiKontroluKendisiHaric(self, girilen_kullanici_adi, guncellenen_hekim_no):
        # Hekimler tablosunda ararken, şu an güncellediğimiz hekimi (hekim_no) dışarıda bırakıyoruz!
        sorgu = """
                SELECT kullanici_adi FROM admin WHERE kullanici_adi = ?
                UNION
                SELECT kullanici_adi FROM hekimler WHERE kullanici_adi = ? AND hekim_no != ?
                UNION
                SELECT kullanici_adi FROM hemsireler WHERE kullanici_adi = ?
            """
        try:
            # Soru işaretleri sırasına göre: (admin için, hekimler için, hekim_no için, hemşireler için)
            self.cursor.execute(sorgu, (
            girilen_kullanici_adi, girilen_kullanici_adi, guncellenen_hekim_no, girilen_kullanici_adi))

            eslesen_kayit = self.cursor.fetchone()
            return eslesen_kayit
        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası",
                                 "kullanici_adiKullanildiMiKontrolu fonksiyonu ->" + str(error))

    #cb_yerler için yerler tablosundan veri çekimi
    def yer_adlarini_cek(self):
        try:
            self.cursor.execute("SELECT yer_kodu,yer_ismi FROM yerler")
            kayitli_yerler = self.cursor.fetchall()
            return kayitli_yerler
        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "yer_adlarini_cek fonksiyonu ->" + str(error))

    # kaydedilecek yeni doktorun yer_ismi yerler tablosunda var mı kontrolü yoksa yerler tablosuna eklicek
    def yerKontoluVeKaydi(self,d_yer):
        try:
            # ---------------- 3. YER KONTROLÜ VE EKLENMESİ ----------------

            # Kullanıcının kutuya yazdığı yer veritabanında var mı?
            self.cursor.execute("SELECT yer_kodu FROM yerler WHERE yer_ismi = ?", (d_yer,))
            yer_sonucu = self.cursor.fetchone()

            if yer_sonucu:
                # Varsa, mevcut yer_kodu'nu kullan
                yer_kodu = yer_sonucu[0]
                return yer_kodu
            else:
                # Yoksa, yeni yer olarak tabloya ekle ve oluşan yeni ID'yi (yer_kodu) al
                self.cursor.execute("INSERT INTO yerler (yer_ismi) VALUES (?)", (d_yer,))
                yer_kodu = self.cursor.lastrowid
                return yer_kodu
        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "yerKontoluVeKaydi fonksiyonu ->" + str(error))

    # Admin yeni doktor kaydi
    def doktorEkle(self,d_adi, d_soyadi, d_tecrube, d_kullanici_adi, d_parola, yer_kodu):
        sorgu = """INSERT INTO hekimler (ad, soyad, tecrube, kullanici_adi, parola, yer_kodu) 
                           VALUES (?, ?, ?, ?, ?, ?)"""

        try:
            self.cursor.execute(sorgu, (d_adi, d_soyadi, d_tecrube, d_kullanici_adi, d_parola, yer_kodu))
            self.baglanti.commit()  # Değişiklikleri veritabanına onayla
        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "doktorEkle fonksiyonu ->" + str(error))

    def doktorGuncelle(self,hekim_no,yeni_ad, yeni_soyad, yeni_tecrube, yeni_k_adi, yeni_parola):

        try:
            sorgu = """UPDATE hekimler 
                           SET ad = ?, soyad = ?, tecrube = ?, kullanici_adi = ?, parola = ? 
                           WHERE hekim_no = ?"""
            self.cursor.execute(sorgu, (yeni_ad, yeni_soyad, yeni_tecrube, yeni_k_adi, yeni_parola, hekim_no))
            self.baglanti.commit()
        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "doktorGuncelle fonksiyonu ->" + str(error))

    def doktorAktiflikGuncelle(self, hekim_no, yeni_durum):
        try:
            sorgu = "UPDATE hekimler SET aktif_mi = ? WHERE hekim_no = ?"
            self.cursor.execute(sorgu, (yeni_durum, hekim_no))
            self.baglanti.commit()
        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "doktorAktiflikGuncelle fonksiyonu -> " + str(error))

    def hemsireMusaitMi(self, girilen_hemsire_no):
        try:
            # 1. KONTROL: Sistemde (hemşireler tablosunda) böyle bir hemşire var mı?
            self.cursor.execute("SELECT hemsire_no FROM hemsireler WHERE hemsire_no = ?", (girilen_hemsire_no,))
            hemsire_var_mi = self.cursor.fetchone()

            if not hemsire_var_mi:
                return "YOK"  # Kayıtlı değil

            # 2. KONTROL: Başka bir doktora (hekimler tablosunda) atanmış mı?
            self.cursor.execute("SELECT hekim_no FROM hekimler WHERE hemsire_no = ?", (girilen_hemsire_no,))
            baska_doktorda_mi = self.cursor.fetchone()

            if baska_doktorda_mi:
                return "DOLU"  # Başka doktora bağlı

            return "UYGUN"  # Hem var hem de boşta!

        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "hemsireMusaitMi fonksiyonu -> " + str(error))
            return "HATA"


    def bostaki_hemsireler(self):
        sorgu = ("SELECT *"
                 "FROM hemsireler "
                 "WHERE hemsire_no NOT IN ("
                 "    SELECT hemsire_no FROM hekimler WHERE hemsire_no IS NOT NULL"
                 ")")

        try:
            self.cursor.execute(sorgu)
            liste = self.cursor.fetchall()
            return liste
        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "bostaki_hemsireler fonksiyonu ->" + str(error))

    def doktoraHemsireAta(self, hekim_no, hemsire_no):
        try:
            sorgu = "UPDATE hekimler SET hemsire_no = ? WHERE hekim_no = ?"
            self.cursor.execute(sorgu, (hemsire_no, hekim_no))
            self.baglanti.commit()
        except Exception as error:
            QMessageBox.critical(None, "Veritabanı Hatası", "doktoraHemsireAta fonksiyonu -> " + str(error))
    #
    def hemsireleriDon(self):
        # "hem" hemşireler, "hek" hekimler, "y" yerler tablosunun kısaltmasıdır.
        # LEFT JOIN ile boştaki hemşirelerin de kaybolmadan listelenmesini sağlıyoruz.
        sorgu = """
                SELECT 
                    hem.hemsire_no, 
                    hem.ad, 
                    hem.soyad, 
                    hem.tecrube, 
                    hem.kullanici_adi, 
                    hem.parola, 
                    y.yer_ismi, 
                    hek.hekim_no,
                    hem.aktif_mi
                FROM hemsireler hem
                LEFT JOIN hekimler hek ON hem.hemsire_no = hek.hemsire_no
                LEFT JOIN yerler y ON hek.yer_kodu = y.yer_kodu
            """

        try:
            self.cursor.execute(sorgu)
            hemsireler_listesi = self.cursor.fetchall()
            return hemsireler_listesi
        except Exception as error:
            # Uyarı: self yerine None koymayı unutmuyoruz :)
            QMessageBox.critical(None, "Veri Tabanı Hatası", "hemsireleriDon fonksiyonu -> " + str(error))

    def hemsireEkle(self, ad, soyad, tecrube, kullanici_adi, parola):
        sorgu = "INSERT INTO hemsireler (ad, soyad, tecrube, kullanici_adi, parola) VALUES (?, ?, ?, ?, ?)"
        try:
            self.cursor.execute(sorgu, (ad, soyad, tecrube, kullanici_adi, parola))
            self.baglanti.commit()
        except Exception as error:
            # self yerine None kuralımız burada da geçerli
            QMessageBox.critical(None, "Veritabanı Hatası", "hemsireEkle fonksiyonu -> " + str(error))

    def hemsireKullaniciAdiKontrolu(self, girilen_kullanici_adi, guncellenen_hemsire_no):
        # Bu kez hemsireler tablosunda arama yaparken, güncellediğimiz hemşireyi dışarıda bırakıyoruz!
        sorgu = """
                SELECT kullanici_adi FROM admin WHERE kullanici_adi = ?
                UNION
                SELECT kullanici_adi FROM hekimler WHERE kullanici_adi = ?
                UNION
                SELECT kullanici_adi FROM hemsireler WHERE kullanici_adi = ? AND hemsire_no != ?
            """
        try:
            # Soru işaretleri sırasına göre parametreleri gönderiyoruz
            self.cursor.execute(sorgu, (
            girilen_kullanici_adi, girilen_kullanici_adi, girilen_kullanici_adi, guncellenen_hemsire_no))
            return self.cursor.fetchone()
        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "hemsireKullaniciAdiKontrolu -> " + str(error))

    def hemsireGuncelle(self, hemsire_no, yeni_ad, yeni_soyad, yeni_tecrube, yeni_k_adi, yeni_parola):
        try:
            sorgu = """UPDATE hemsireler 
                       SET ad = ?, soyad = ?, tecrube = ?, kullanici_adi = ?, parola = ? 
                       WHERE hemsire_no = ?"""
            self.cursor.execute(sorgu, (yeni_ad, yeni_soyad, yeni_tecrube, yeni_k_adi, yeni_parola, hemsire_no))
            self.baglanti.commit()
        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "hemsireGuncelle fonksiyonu -> " + str(error))

    def hemsireAktiflikGuncelle(self, hemsire_no, yeni_durum):
        try:
            sorgu = "UPDATE hemsireler SET aktif_mi = ? WHERE hemsire_no = ?"
            self.cursor.execute(sorgu, (yeni_durum, hemsire_no))
            self.baglanti.commit()
        except Exception as error:
            QMessageBox.critical(None, "Veri Tabanı Hatası", "hemsireAktiflikGuncelle fonksiyonu -> " + str(error))

#Veri tabanına ulaşacağımız obje
vt = veriTabani()















