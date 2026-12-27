# Ad Soyad: Gökdeniz Demirbağ
# Numara: 20253004005
# Tarih: 23.12.2026
# Açıklama: Tkinter arayüzlü Adam Asmaca oyunu
import random
import tkinter as tk

KELIMELER = ["elma", "kitap", "masa", "bilgisayar", "klavye", "ırmak",
             "ağaç", "güneş", "kalem", "program", "deniz", "istanbul"]
HARFLER = "abcçdefgğhıijklmnoöprsştuüvyz"
HAK = 6
ARKA = "#1e1e2e"
YAZI = "#ffffff"


def buyut(harf):
    # Türkçe i harfini doğru büyütür
    return harf.replace("i", "İ").upper()


def daragaci_ciz():
    # Tuvali temizleyip boş darağacını çizer
    tuval.delete("all")
    for cizgi in [(30, 230, 150, 230), (60, 230, 60, 20),
                  (60, 20, 160, 20), (160, 20, 160, 45)]:
        tuval.create_line(cizgi, fill=YAZI, width=4)


def parca_ciz(yanlis):
    # Yanlış sayısına göre adamın sıradaki parçasını çizer
    renk = "#f38ba8"
    if yanlis == 1:
        tuval.create_oval(140, 45, 180, 85, outline=renk, width=4)
    else:
        parcalar = [(160, 85, 160, 150), (160, 100, 130, 130),
                    (160, 100, 190, 130), (160, 150, 135, 195),
                    (160, 150, 185, 195)]
        tuval.create_line(parcalar[yanlis - 2], fill=renk, width=4)


def kelimeyi_goster():
    # Bilinen harfleri açık, bilinmeyenleri _ olarak yazar
    metin = ""
    for harf in kelime[0]:
        if harf in tahminler:
            metin += buyut(harf) + " "
        else:
            metin += "_ "
    kelime_etiketi.config(text=metin)


def oyunu_bitir(mesaj):
    # Sonucu yazar ve tüm harf düğmelerini kapatır
    durum_etiketi.config(text=mesaj)
    for dugme in dugmeler:
        dugme.config(state="disabled")


def tahmin_et(sira):
    # Tıklanan harfi kontrol eder
    harf = HARFLER[sira]
    tahminler.add(harf)
    dugmeler[sira].config(state="disabled")
    if harf not in kelime[0]:
        yanlis[0] += 1
        parca_ciz(yanlis[0])
    kelimeyi_goster()
    durum_etiketi.config(text="Kalan hak: " + str(HAK - yanlis[0]))

    if set(kelime[0]) <= tahminler:
        oyunu_bitir("Tebrikler, kazandın!")
    elif yanlis[0] == HAK:
        oyunu_bitir("Kaybettin. Kelime: " + buyut(kelime[0]))


def yeni_oyun():
    # Yeni kelime seçip ekranı sıfırlar
    kelime[0] = random.choice(KELIMELER)
    tahminler.clear()
    yanlis[0] = 0
    daragaci_ciz()
    kelimeyi_goster()
    durum_etiketi.config(text="Kalan hak: " + str(HAK))
    for dugme in dugmeler:
        dugme.config(state="normal")


pencere = tk.Tk()
pencere.title("Adam Asmaca")
pencere.config(bg=ARKA, padx=20, pady=20)
pencere.resizable(False, False)

kelime = [""]
yanlis = [0]
tahminler = set()
dugmeler = []

tuval = tk.Canvas(pencere, width=220, height=250, bg=ARKA,
                  highlightthickness=0)
tuval.pack()
kelime_etiketi = tk.Label(pencere, font=("Consolas", 24, "bold"),
                          bg=ARKA, fg=YAZI)
kelime_etiketi.pack(pady=10)
durum_etiketi = tk.Label(pencere, font=("Arial", 13), bg=ARKA, fg="#a6e3a1")
durum_etiketi.pack(pady=5)

cerceve = tk.Frame(pencere, bg=ARKA)
cerceve.pack(pady=10)
for i in range(len(HARFLER)):
    dugme = tk.Button(cerceve, text=buyut(HARFLER[i]), width=3,
                      font=("Arial", 12), command=lambda i=i: tahmin_et(i))
    dugme.grid(row=i // 8, column=i % 8, padx=2, pady=2)
    dugmeler.append(dugme)

tk.Button(pencere, text="Yeni Oyun", font=("Arial", 12),
          command=yeni_oyun).pack(pady=5)

yeni_oyun()
pencere.mainloop()
