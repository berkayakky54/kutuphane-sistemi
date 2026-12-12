import zmq
import json

context = zmq.Context()
socket = context.socket(zmq.REP)
socket.bind("tcp://*:5555")

print("Sunucu calisiyor...")

while True:
    gelen = socket.recv_json()
    islem = gelen["islem"]

    dosya = open("ornek.json", "r")
    veriler = json.load(dosya)
    dosya.close()

    if islem == "listele":
        cevap = {"durum": "ok", "kitaplar": veriler["kitaplar"]}

    elif islem == "ara":
        kelime = gelen["kelime"].lower()
        bulunanlar = []
        for kitap in veriler["kitaplar"]:
            if kelime in kitap["ad"].lower() or kelime in kitap["yazar"].lower():
                bulunanlar.append(kitap)
        cevap = {"durum": "ok", "kitaplar": bulunanlar}

    elif islem == "ekle":
        yeni_kitap = {
            "ad": gelen["ad"],
            "yazar": gelen["yazar"],
            "isbn": gelen["isbn"],
            "adet": int(gelen["adet"])
        }
        veriler["kitaplar"].append(yeni_kitap)
        dosya = open("ornek.json", "w")
        json.dump(veriler, dosya, indent=4)
        dosya.close()
        cevap = {"durum": "ok", "mesaj": "Kitap eklendi"}

    elif islem == "odunc":
        isbn = gelen["isbn"]
        kisi = gelen["kisi"]
        cevap = {"durum": "hata", "mesaj": "Kitap bulunamadi veya stok yok"}

        for kitap in veriler["kitaplar"]:
            if kitap["isbn"] == isbn and kitap["adet"] > 0:
                kitap["adet"] = kitap["adet"] - 1
                veriler["odunc"].append({"isbn": isbn, "kisi": kisi})
                dosya = open("ornek.json", "w")
                json.dump(veriler, dosya, indent=4)
                dosya.close()
                cevap = {"durum": "ok", "mesaj": "Kitap odunc verildi"}
                break

    elif islem == "iade":
        isbn = gelen["isbn"]
        kisi = gelen["kisi"]
        cevap = {"durum": "hata", "mesaj": "Odunc kaydi bulunamadi"}

        for kayit in veriler["odunc"]:
            if kayit["isbn"] == isbn and kayit["kisi"] == kisi:
                veriler["odunc"].remove(kayit)
                for kitap in veriler["kitaplar"]:
                    if kitap["isbn"] == isbn:
                        kitap["adet"] = kitap["adet"] + 1
                dosya = open("ornek.json", "w")
                json.dump(veriler, dosya, indent=4)
                dosya.close()
                cevap = {"durum": "ok", "mesaj": "Kitap iade edildi"}
                break

    socket.send_json(cevap)