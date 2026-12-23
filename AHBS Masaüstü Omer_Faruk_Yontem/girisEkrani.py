import sys

from PyQt5.QtWidgets import QDesktopWidget, QMessageBox

import admin.adminAnaEkran
import anaEkranHemsire
import veriTabani
from PyQt5 import QtWidgets
import anaEkran



class GirisEkrani(QtWidgets.QWidget):

    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        # 1. Giriş kutusunu oluştur (Daire olacak çerçeve)
        self.daire_cerceve = QtWidgets.QFrame()
        self.daire_cerceve.setFixedSize(400, 400)  # Kare olmazsa daire olmaz

        # 2. Mevcut elemanların (Koduna hiç dokunmadım)
        self.name = QtWidgets.QLineEdit()
        self.name.setPlaceholderText("Kullanıcı adınızı giriniz ")
        self.password = QtWidgets.QLineEdit()
        self.password.setPlaceholderText("Parolanızı girin")
        self.password.setEchoMode(QtWidgets.QLineEdit.Password)
        self.girisButon = QtWidgets.QPushButton("Giriş yap")
        self.girisButon.setStyleSheet("border: 1px solid black;")

        # 3. Elemanları dairenin içine koyan layout
        v_box = QtWidgets.QVBoxLayout()
        v_box.addStretch()
        v_box.addWidget(self.name)
        v_box.addWidget(self.password)
        v_box.addWidget(self.girisButon)
        v_box.addStretch()
        v_box.setContentsMargins(50, 50, 50, 50)
        self.daire_cerceve.setLayout(v_box)  # v_box artık dairenin içinde

        # 4. Daireyi tam ortaya yerleştiren h_box
        h_box = QtWidgets.QHBoxLayout()
        h_box.addStretch()
        h_box.addWidget(self.daire_cerceve)  # Artık ekrana direkt v_box değil, daire_cerceve basıyoruz
        h_box.addStretch()

        # 5. Stil güncellendi
        self.setStyleSheet("""
            GirisEkrani { background-color: #3498db; } /* Dış arka plan mavi */
            QFrame { 
                background-color: white; 
                border-radius: 200px; /* Daire efekti */
            }

            QLineEdit {
                border: 2px solid #dcdcdc;
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
                background-color: #f9f9f9;
            }
            QPushButton {
                background-color: #3498db;
                color: white;
                border-radius: 8px;
                padding: 10px;
                font-weight: bold;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #2980b9; /* Üzerine gelince (Biraz koyu) */
            }
            QPushButton:pressed {
                background-color: #1c598a; /* En koyu mavi */
                padding-top: 15px; /* Hafif bir basılma efekti verir */
            }
        """)

        self.setLayout(h_box)  # h_box'ı ana layout olarak atadık
        self.setWindowTitle("𝘈𝘏𝘉𝘚 - 𝘈𝘪𝘭𝘦 𝘏𝘦𝘬𝘪𝘮𝘭𝘪𝘨𝘪 𝘉𝘪𝘭𝘨𝘪 𝘚𝘪𝘴𝘵𝘦𝘮𝘪")
        self.setGeometry(700, 200, 500, 500)
        self.girisButon.clicked.connect(self.girisFonksiyonu)

    def girisFonksiyonu(self):
        okunana_deger = veriTabani.vt.girisKontrol(self)
        if(okunana_deger == "Doktor"):
            self.anaEkran = anaEkran.AnaEkran()
            self.anaEkran.showMaximized()
            self.close()
        elif(okunana_deger == "Hemşire"):
            self.anaEkranHemsire = anaEkranHemsire.AnaEkranHemsire()
            self.anaEkranHemsire.showMaximized()
            self.close()
        elif (okunana_deger == "Admin"):
            self.adminAnaPanel = admin.adminAnaEkran.AdminAnaEkran()
            pencere_geometrisi = self.adminAnaPanel.frameGeometry()  # Pencerenin boyutlarını al
            ekran_merkezi = QDesktopWidget().availableGeometry().center()  # Monitörün tam merkez noktasını bul
            pencere_geometrisi.moveCenter(ekran_merkezi)  # Pencerenin merkezini monitörün merkezine taşı
            self.adminAnaPanel.move(pencere_geometrisi.topLeft())  # Pencereyi yeni koordinatına oturt
            self.adminAnaPanel.show()
            self.close()
        elif (okunana_deger == "Aktif Değil"):
            QMessageBox.warning(self, "Uyarı",
                                "Giriş yapmak istediğiniz hesap askıya alınmıştır.(Uygulama Yöneticileri ile iletişime geçebilirsiniz).")
        else :
            QtWidgets.QMessageBox.warning(self, "Hatalı Giriş", "Kullanıcı adı veya şifre yanlış!")



"""app = QtWidgets.QApplication(sys.argv)
pencerem = GirisEkrani()
pencerem.show()
sys.exit(app.exec_())"""