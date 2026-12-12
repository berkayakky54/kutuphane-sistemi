import sys
import zmq
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QListWidget, QInputDialog, QMessageBox

context = zmq.Context()
socket = context.socket(zmq.REQ)
socket.connect("tcp://localhost:5555")

app = QApplication(sys.argv)
pencere = QWidget()
pencere.setWindowTitle("Kutuphane")
pencere.resize(400, 400)

duzen = QVBoxLayout()
liste = QListWidget()

def listele():
    socket.send_json({"islem": "listele"})
    cevap = socket.recv_json()
    liste.clear()
    for kitap in cevap["kitaplar"]:
        yazi = kitap["ad"] + " - " + kitap["yazar"] + " | ISBN: " + kitap["isbn"] + " | Adet: " + str(kitap["adet"])
        liste.addItem(yazi)

def ara():
    kelime, tamam = QInputDialog.getText(pencere, "Ara", "Kitap veya yazar adi:")
    if tamam:
        socket.send_json({"islem": "ara", "kelime": kelime})
        cevap = socket.recv_json()
        liste.clear()
        for kitap in cevap["kitaplar"]:
            yazi = kitap["ad"] + " - " + kitap["yazar"] + " | ISBN: " + kitap["isbn"] + " | Adet: " + str(kitap["adet"])
            liste.addItem(yazi)

def ekle():
    ad, tamam1 = QInputDialog.getText(pencere, "Ekle", "Kitap adi:")
    yazar, tamam2 = QInputDialog.getText(pencere, "Ekle", "Yazar:")
    isbn, tamam3 = QInputDialog.getText(pencere, "Ekle", "ISBN:")
    adet, tamam4 = QInputDialog.getText(pencere, "Ekle", "Adet:")
    if tamam1 and tamam2 and tamam3 and tamam4:
        socket.send_json({"islem": "ekle", "ad": ad, "yazar": yazar, "isbn": isbn, "adet": adet})
        cevap = socket.recv_json()
        QMessageBox.information(pencere, "Bilgi", cevap["mesaj"])
        listele()

def odunc():
    isbn, tamam1 = QInputDialog.getText(pencere, "Odunc", "ISBN:")
    kisi, tamam2 = QInputDialog.getText(pencere, "Odunc", "Kullanici adi:")
    if tamam1 and tamam2:
        socket.send_json({"islem": "odunc", "isbn": isbn, "kisi": kisi})
        cevap = socket.recv_json()
        QMessageBox.information(pencere, "Bilgi", cevap["mesaj"])
        listele()

def iade():
    isbn, tamam1 = QInputDialog.getText(pencere, "Iade", "ISBN:")
    kisi, tamam2 = QInputDialog.getText(pencere, "Iade", "Kullanici adi:")
    if tamam1 and tamam2:
        socket.send_json({"islem": "iade", "isbn": isbn, "kisi": kisi})
        cevap = socket.recv_json()
        QMessageBox.information(pencere, "Bilgi", cevap["mesaj"])
        listele()

btn_listele = QPushButton("Listele")
btn_listele.clicked.connect(listele)

btn_ara = QPushButton("Ara")
btn_ara.clicked.connect(ara)

btn_ekle = QPushButton("Kitap Ekle")
btn_ekle.clicked.connect(ekle)

btn_odunc = QPushButton("Odunc Al")
btn_odunc.clicked.connect(odunc)

btn_iade = QPushButton("Iade Et")
btn_iade.clicked.connect(iade)

duzen.addWidget(liste)
duzen.addWidget(btn_listele)
duzen.addWidget(btn_ara)
duzen.addWidget(btn_ekle)
duzen.addWidget(btn_odunc)
duzen.addWidget(btn_iade)

pencere.setLayout(duzen)
listele()
pencere.show()
sys.exit(app.exec_())