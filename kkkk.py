# talaba = {"ism": "Alibek", "yosh": 20, "shahar": "Toshkent"}
# print(talaba)
# oldik = talaba["shahar"]
# print(oldik)
# kurs = {
#     "nomi": "Python dasturlash",
#     "pullik": False,
#     "dars_soni": 48,
#     "mavzular":["o'zgaruvchilar", "Funksiyalar", "OOP"],
# }
# print(kurs)
# print(len(kurs)
# meva = {
#     "nomi": "Tarvuz",
#     "rangi": "yashil",
#     "narxi": 12000
# }
# print(meva)
# kitob = {
#     "nomi": "O'tkan kunlar",
#     "muallif": "Abdulla Qodiriy",
#     "sahifa": "320"
# }
# print(kitob["muallif"])
# maktab = {
#     "nomi": "27-maktab",
#     "oquvchilar_soni": 276,
#     "Shahar": "Bostanliq"
# }
# print(maktab.get("Shahar"))
# Dokon = {
#     "nomi": "Havas",
#     "manzil": "Bogishomal",
#     "telefon": "+998754452211"
# }
# print(Dokon.get("nomi"))
# # for
# from unittest import case
#
# mport math
# print(math.ipi > 3)   "c": "gilos",
#      "d": "anor"
#  }
# print(mevalar.values())
# qiymatlar_list = list(mevalar.values())
# print(qiymatlar_list)
#
# telefon = {
#     "model": "iphone",
#     "narxi": 1000,
#     "rangi": "qora"
# }
# v = telefon.values()
# print("Boshlanish:", v)
# telefon["narxi"] = 1200
# print("1-o'zgarishdan keyin:", v)
# telefon["narxi"] = 1750
# print("2-o'zgarishdan keyin:", v)
#
# oila = {
#     "ota": "Ali",
#     "ona": "Zarina",
#     "bola": "Hasan"
# }
# v = oila.values()
# print("Qo'shishdan oldin:", v)
#
# son = int(input("tort xonali son kiriting = "))
# birlar = son % 10
# onlar = son // 10 % 10
# yuzlar = son // 100 % 10
# minglar = son // 1000
# on minglar = son // 1000 % 10
# match on minglar:
#     case 1: print("o'n ming ", end='')
#     case 2: print("yigirma ming ", end='')
#     case 3: print("o'ttiz ming ", end='')
#     case 4: print("qiriq ming ", end='')
#     case 5: print("ellik ming ", end='')
#     case 6: print("oltmush ming ", end='')
#     case 7: print("yetmush ming ", end='')
#     case 8: print("sakkiz ming ", end='')
#     case 9: print("toqqiz ming ", end='')
# match minglar:
#     case 1: print("bir ming ", end='')
#     case 2: print("ikki ming ", end='')
#     case 3: print("uch ming ", end='')
#     case 4: print("tort ming ", end='')
#     case 5: print("besh ming ", end='')
#     case 6: print("olti ming ", end='')
#     case 7: print("yetti ming ", end='')
#     case 8: print("sakkiz ming ", end='')
#     case 9: print("toqqiz ming ", end='')
# match yuzlar:
#     case 1: print("bir yuz ", end='')
#     case 2: print("ikki yuz ", end='')
#     case 3: print("uch yuz ", end='')
#     case 4: print("tort yuz ", end='')
#     case 5: print("besh yuz ", end='')
#     case 6: print("olti yuz ", end='')
#     case 7: print("yetti yuz ", end='')
#     case 8: print("sakkiz yuz ", end='')
#     case 9: print("toqqiz yuz ", end='')
# match onlar:
#     case 1: print("o'n ", end='')
#     case 2: print("yigirma ", end='')
#     case 3: print("o'ttiz ", end='')
#     case 4: print("qiriq ", end='')
#     case 5: print("ellik ", end='')
#     case 6: print("oltmush ", end='')
#     case 7: print("yetmush ", end='')
#     case 8: print("sakson ", end='')
#     case 9: print("toqqson ", end='')
# match birlar:
#     case 1: print("bir ", end='')
#     case 2: print("ikki ", end='')
#     case 3: print("uch ", end='')
#     case 4: print("tort ", end='')
#     case 5: print("besh ", end='')
#     case 6: print("olti ", end='')
#     case 7: print("yetti ", end='')
#     case 8: print("sakkiz ", end='')
#     case 9: print("toqqiz ", end='')
from unittest import case

# mevalar = ["olna", "nok", "gilos", "shaftoli"]
# mevalar.append("malina")
# print(mevalar)
# mevalar = {
#      "a": "olma",
#      "b": "banan",


# import qrcode
# url = input("Havole(ling)ni kiriting: ").strip()
# file_path = "D:\\bunyod\\superman\\ghjgj.png"
# qr = qrcode.QRCode(
#     version=1,
#     box_size=10,
#     border=5,
# )
# qr.add_data(url)
# qr.make(fit=True)
# img = qr.make_image(fill_color="black", back_color="white")
# img.save(file_path)
# print("QR Code tayyor bo'di")


#
# day = int(input("Kun raqamini kiriting (1-7):"))
# match day:
#     case 1: print("Dushanba")
#     case 2: print("Seshanba")
#     case 3: print("Chorshanba")
#     case 4: print("Payshanba")
#     case 5: print("Juma")
#     case 6: print("Shanba")
#     case 7: print("Yakshanba")
#     case _: print("Xato: 1-7 oralig'ida son kiriting")
#
# k = int(input("Boha raqamini kiriting (1-5): "))
# match k:
#     case 1: print("yomon")
#     case 2: print("qoniqarsiz")
#     case 3: print("qoniqarli")
#     case 4: print("yaxshi")
#     case 5: print("a'lo")
#     case _: print("xato")
#
# oy = int(input("Oy raqamini kiriting (1-12): "))
# match oy:
#     case 12 | 1 | 2: print("qish")
#     case 3 | 4 | 5: print("bohor")
#     case 6 | 7 | 8: print("yoz")
#     case 9 | 10 | 11: print("kuz")
#     case _: print("Xato: 1-12 oralig'ida son kiriting")

# oy = int(input("Oy raqamini kiriting (1-12): "))
# match oy:
#     case 1 | 3 | 5 | 7 | 8 | 10 | 12: print("31 kun")
#     case 4 | 6 | 9 | 11:               print("30 kun ")
#     case 2:                             print("28 kun")
#     case _: print("Xato: 1-12 oralig'ida son kiriting")
#
# birlik = int(input("Uzunlik birligini kiriting (1-desimetr, 2-kilometr, 3-metr, 4-millimetr, 5-santimetr): "))
# qiymat = float(input("Uzunlik qiymatini kiriting: "))
# match birlik:
#     case 1: print(f"Metrlarda: {qiymat * 0.1} metr")
#     case 2: print(f"Metrlarda: {qiymat * 1000} metr")
#     case 3: print(f"Metrlarda: {qiymat} metr")
#     case 4: print(f"Metrlarda: {qiymat * 0.001} metr")
#     case 5: print(f"Metrlarda: {qiymat * 0.01} metr")
#     case _: print("Xato: 1-5 oralig'ida birlik kiriting")
#
# birlik = int(input("Og'irlik birligini kiriting (1-kilogram, 2-milligram, 3-gramm, 4-tonna, 5-sentner):"))
# qiymat = float(input("Og'irlik qiymatini kiriting: "))
# match birlik:
#     case 1: print(f"Kilogrammda: {qiymat} kg")
#     case 2: print(f"Kilogrammda: {qiymat * 0.000001} kg")
#     case 3: print(f"Kilogrammda: {qiymat * 0.001} kg")
#     case 4: print(f"Kilogrammda: {qiymat * 1000} kg")
#     case 5: print(f"Kilogrammda: {qiymat * 100} kg")
#     case _: print("Xato: 1-5 oralig'ida birlik kiriting")
#
# D = int(input("Kun (D) kiriting: "))
# M = int(input("Oy (M) kiriting: "))
# kunlar = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
# jami = sum(kunlar[:M-1])+ D
# match jami:
#     case _ if jami <= 365:
#         print(f"Yilnig {jami}-kuni")
#     case _:
#         print("Xato: sana nato'g'ri kiritildi")


#
# Y = input("Robot yo'nalishini kiriting (s/j/q/g): ")
# K = int(input("Buyruq kiriting (0-davom, 1-chapga, 2-o'ngga): "))
#
# chapga = {"s": "g", "g": "j", "j": "q", "q": "s"}
# ongga = {"s": "q", "q": "j", "j": "g", "g": "s"}
#
# match K:
#     case 0:
#         print(f"Robot yo'nalishi: {Y}")
#     case 1:
#         print(f"Robot yo'nalishi: {chapga[Y]}")
#     case 2:
#         print(f"Robot yo'nalishi: {ongga[Y]}")
#     case _:
#         print("Xato buyruq")

#
# D = int(input("Kun (D) kiriting: "))
# M = int(input("Oy (M) kiriting: "))
# kunlar = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
# if D < kunlar[M - 1]:
#     keyingi_D = D + 1
#     keyingi_M = M
# elif M < 12:
#     keyingi_D = 1
#     keyingi_M = M + 1
# else:
#     keyingi_D = 1
#     keyingi_M = 1
# print(f"Keyingi sana: {keyingi_D}-{keyingi_M}")


#
# C = input("Lakotr yo'nalishi (s/j/q/g): ").lower()
# K1 = int(input("Birinchi buyruq (0-o'ngga, 1-chapga, 2-180): "))
# K2 = int(input("Ikkinchi buyrug (0-o'ngga, 1-chapga, 2-180): "))
#
# chapga = {"s": "g", "g": "j", "j": "q", "q": "s"}
# ongga = {"s": "q", "q": "j", "j": "g", "g": "s"}
# taskari = {"s": "j", "j": "s", "q": "g", "g": "q"}
#
# match K1:
#     case 0:
#         C = ongga[C]
#     case 1:
#         C = chapga[C]
#     case 2:
#         C = taskari[C]
#     case _:
#         pass
# match K2:
#     case 0:
#         C = ongga[C]
#     case 1:
#         C = chapga[C]
#     case 2:
#         C = taskari[C]
#     case _:
#         pass
# print(f"Lakatr yo'nalishi: {C}")


#
# print("       SEZAR SHIFRLASH DASTURI")
#
# # --- Alfavitlar ---
# kichik = list("abcdefghijklmnopqrstuvwxyz")
# katta = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
#
# # Foydalanuvchidan ma'lumot olish
#
# print("\nNima qilmoqchisiz?")
# print("  1 - Shifrlash   (matnni yashirish)")
# print("  2 - Deshifrlash (matnni ochish)")
#
# tanlov = input("\nTanlovingiz (1 yoki 2): ")
# matn   = input("Matningizni kiriting      : ")
# kalit  = int(input("Kalitni kiriting (0-26): "))
#
# # { kalit: qiymat   HAR BIR element UCHUN   ro'yxatda }
#
# match tanlov:
#     case "1":  # SHIFRLASH - o'ngga siljitish
#         kichik_shifr = { kichik[i] : kichik[(i + kalit) % 26]  for i in range(26) }
#         katta_shifr  = { katta[i]  : katta[(i + kalit) % 26]   for i in range(26) }
#
#     case "2":  # DESHIFRLASH - chapga siljitish
#         kichik_shifr = { kichik[i] : kichik[(i - kalit) % 26]  for i in range(26) }
#         katta_shifr  = { katta[i]  : katta[(i - kalit) % 26]   for i in range(26) }
#
#     case _:
#         print("\n❌ Noto'g'ri tanlov! Faqat 1 yoki 2 kiriting.")
#         kichik_shifr = {}
#         katta_shifr  = {}
#
# # List comprehension bilan matnni o'zgartirish
#
# # [ ifoda   HAR BIR harf UCHUN   matndagi ]
#
# natija_list = [
#     kichik_shifr[harf] if harf in kichik_shifr else
#     katta_shifr[harf]  if harf in katta_shifr  else
#     harf
#     for harf in matn ]
#
# # Ro'yxatdagi harflarni bitta satrga birlashtirish
# natija = "".join(natija_list)
#
# match tanlov:
#     case "1":
#         print("\n✅ Shifrlangan matn   :", natija)
#     case "2":
#         print("\n✅ Deshifrlangan matn :", natija)
#
# print("       Dastur tugadi!")
#



















































