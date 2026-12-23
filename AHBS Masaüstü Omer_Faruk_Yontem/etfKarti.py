from PyQt5 import QtWidgets, uic
from PyQt5.QtCore import Qt

import adresDegistirmePaneli
import veriTabani

class EtfKarti(QtWidgets.QMainWindow):

    def __init__(self):
        super().__init__()
        # 1. ADIM: Qt Designer'da yaptığın tasarımı yüklüyoruz
        try:
            uic.loadUi('etfKarti.ui', self)
        except FileNotFoundError :
            print("Hata : .ui dosyası bulunamadi")

        self.bilgileri_doldur()
        self.hane_tablosunu_doldur()
        self.adresDegistir_butonu.clicked.connect(self.adresPaneliAc)

    def bilgileri_doldur(self):
        self.kisi_tc.setText(veriTabani.seciliHastaBilgisi.tc)
        self.kisi_adi.setText(veriTabani.seciliHastaBilgisi.ad)
        self.kisi_soyadi.setText(veriTabani.seciliHastaBilgisi.soyad)
        self.kisi_il.setText(veriTabani.seciliHastaBilgisi.il)
        self.kisi_ilce.setText(veriTabani.seciliHastaBilgisi.ilce)
        self.kisi_mahalle_koy.setText(veriTabani.seciliHastaBilgisi.mahalle)
        self.kisi_cadde.setText(veriTabani.seciliHastaBilgisi.cadde)
        self.kisi_apartman.setText(veriTabani.seciliHastaBilgisi.apartman_adi)
        self.kisi_dis_kapi.setText(veriTabani.seciliHastaBilgisi.dis_kapi_no)
        self.kisi_ic_kapi.setText(veriTabani.seciliHastaBilgisi.ic_kapi_no)
        self.kisi_aciklama.setText(veriTabani.seciliHastaBilgisi.aciklama)


    def hane_tablosunu_doldur(self):
        liste = veriTabani.vt.ayni_hane_listesi(self.kisi_il.text(),self.kisi_ilce.text(),
                                                self.kisi_mahalle_koy.text(),
                                                self.kisi_cadde.text(),
                                                self.kisi_apartman.text(),
                                                self.kisi_dis_kapi.text(),self.kisi_ic_kapi.text())

        self.tabloyaListele(liste)


    def tabloyaListele(self,liste):
        tablo_basliklari = ["T.C. Kimlik No","Adı","Soyadı","Telefon Numarası",
                            "Cinsiyet","Kan Grubu","Medeni Hal"]
        self.table_hane.clear()
        self.table_hane.setColumnCount(len(tablo_basliklari))
        self.table_hane.setHorizontalHeaderLabels(tablo_basliklari)
        self.table_hane.setRowCount(len(liste))

        for satirIndex,satirListe in enumerate(liste):
            for sutunIndex,eleman in enumerate(satirListe):
                item = QtWidgets.QTableWidgetItem(str(eleman))
                item.setTextAlignment(Qt.AlignCenter)
                self.table_hane.setItem(satirIndex,sutunIndex,item)

    def adresPaneliAc(self):
        self.adresPaneli =adresDegistirmePaneli.AdresDegistirmePaneli()
        self.adresPaneli.guncellendiSinyali.connect(self.bilgileri_doldur)
        self.adresPaneli.guncellendiSinyali.connect(self.hane_tablosunu_doldur)
        self.adresPaneli.show()


