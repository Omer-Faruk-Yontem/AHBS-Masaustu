from PyQt5 import QtWidgets, uic
import veriTabani
import yakinBilgileriniGuncellemePaneli


class KisiKarti(QtWidgets.QMainWindow):

    def __init__(self):
        super().__init__()
        # 1. ADIM: Qt Designer'da yaptığın tasarımı yüklüyoruz
        try:
            uic.loadUi('kisiKarti.ui', self)
        except FileNotFoundError :
            print("Hata : .ui dosyası bulunamadi")

        self.bilgileri_doldur()
        self.yakiniDuzenle_butonu.clicked.connect(self.yakinPaneliAc)


    def bilgileri_doldur(self):
        # Kişi Bilgileri
        self.tc.setText(veriTabani.seciliHastaBilgisi.tc)
        self.ad.setText(veriTabani.seciliHastaBilgisi.ad)
        self.soyad.setText(veriTabani.seciliHastaBilgisi.soyad)
        self.cinsiyet.setText(veriTabani.seciliHastaBilgisi.cinsiyet)
        self.kan.setText(veriTabani.seciliHastaBilgisi.kan_grubu)
        self.dogum_tarihi.setText(veriTabani.seciliHastaBilgisi.dogum_tarihi)
        self.dogum_yer.setText(veriTabani.seciliHastaBilgisi.dogum_yeri)
        self.anne_adi.setText(veriTabani.seciliHastaBilgisi.anne_adi)
        self.baba_adi.setText(veriTabani.seciliHastaBilgisi.baba_adi)
        self.tel.setText(veriTabani.seciliHastaBilgisi.telefon_no)
        self.aile_hekimi.setText("Dr. "+veriTabani.seciliHastaBilgisi.aileHekimi_adi_soyadi)
        self.aciklama.setText(veriTabani.seciliHastaBilgisi.aciklama)
        # Adres Bilgileri
        self.il.setText(veriTabani.seciliHastaBilgisi.il)
        self.ilce.setText(veriTabani.seciliHastaBilgisi.ilce)
        self.mahalle.setText(veriTabani.seciliHastaBilgisi.mahalle)
        self.cadde.setText(veriTabani.seciliHastaBilgisi.cadde)
        #Yakın Bilgileri
        self.yakin_adi.setText(veriTabani.seciliHastaBilgisi.yakin_ad)
        self.yakin_soyadi.setText(veriTabani.seciliHastaBilgisi.yakin_soyad)
        self.yakin_derece.setText(veriTabani.seciliHastaBilgisi.yakin_akraba_derecesi)
        self.yakin_tel.setText(veriTabani.seciliHastaBilgisi.yakin_tel)
        self.yakin_aciklama.setText(veriTabani.seciliHastaBilgisi.yakin_aciklama)

    def yakinPaneliAc(self):
        self.yakinPaneli = yakinBilgileriniGuncellemePaneli.YakinBilgileriniGuncellemePaneli()
        self.yakinPaneli.guncellendiSinyali.connect(self.bilgileri_doldur)
        self.yakinPaneli.show()
