import sys
from PyQt5.QtWidgets import *
import girisEkrani


def main():
    app = QApplication(sys.argv)
    giris = girisEkrani.GirisEkrani()
    giris.show()
    sys.exit(app.exec_())

if __name__ == "__main__":  
    main()

# temizle butonuna ayar çekilecek (arama butonuna çekmiştik)
# kişi listesi butonunuda unutma
