from baza import *

while True:
    tanlov = input("""
    --- KITOBLAR BAZASI ---
    1. Ko'rish
    2. Kiritish
    3. O'chirish
    4. O'zgartirish
    5. Qidirish
    6. Sotib olish
    7. Foydalanuvchi kitob sotadi
    0. Chiqish
Tanlov: """)

    if tanlov == "1":
        chiqarish()

    elif tanlov == "2":
        nomi = input("Nomi: ")
        narxi = int(input("Narxi: "))
        soni = int(input("Soni: "))
        kitob_qoshish(nomi, narxi, soni)

    elif tanlov == "3":
        chiqarish()
        ID = int(input("ID: "))
        ochirish_id(ID)

    elif tanlov == "4":
        chiqarish()
        ID = int(input("ID: "))
        yangi_soni = int(input("Yangi soni: "))
        ozgartirish_id(ID, yangi_soni)

    elif tanlov == "5":
        nomi = input("Qidirilayotgan nom: ")
        qidirish_ism(nomi)

    elif tanlov == "6":
        chiqarish()
        ID = int(input("ID: "))
        sotib_olish(ID)

    elif tanlov == "7":
        nomi = input("Nomi: ")
        narxi = int(input("Narxi: "))
        soni = int(input("Soni: "))
        kitob_qoshish(nomi, narxi, soni)
        print("Kitob qabul qilindi!")

    elif tanlov == "0":
        print("Dastur tugadi.")
        break

    else:
        print("Noto‘g‘ri tanlov!")
