def yozish(kitoblar):
    with open("fayl_nomi.txt", "w") as f:
        for i in kitoblar:
            f.write(f"{i['nomi']}\t{i['narxi']}\t{i['soni']}\n")


def oqish() -> list:
    try:
        with open("fayl_nomi.txt", "r") as f:
            data = f.read().strip()

        if not data:
            return []

        kitoblar = []
        for qator in data.split("\n"):
            nomi, narxi, soni = qator.split("\t")
            kitoblar.append({
                "nomi": nomi,
                "narxi": int(narxi),
                "soni": int(soni)
            })
        return kitoblar

    except FileNotFoundError:
        return []


def chiqarish():
    kitoblar = oqish()

    if not kitoblar:
        print("Hozircha kitob yo‘q.")
        return

    print("\nID | Nomi | Narxi | Soni")
    print("-" * 40)
    for i, k in enumerate(kitoblar):
        print(f"{i} | {k['nomi']} | {k['narxi']} | {k['soni']}")


def kitob_qoshish(nomi, narxi, soni):
    kitoblar = oqish()
    kitoblar.append({"nomi": nomi, "narxi": narxi, "soni": soni})
    yozish(kitoblar)


def ochirish_id(ID):
    kitoblar = oqish()
    if 0 <= ID < len(kitoblar):
        kitoblar.pop(ID)
        yozish(kitoblar)
        print("Kitob o‘chirildi.")
    else:
        print("ID noto‘g‘ri!")


def ozgartirish_id(ID, soni):
    kitoblar = oqish()
    if 0 <= ID < len(kitoblar):
        kitoblar[ID]["soni"] = soni
        yozish(kitoblar)
        print("O‘zgartirildi.")
    else:
        print("ID noto‘g‘ri!")


def qidirish_ism(nomi):
    kitoblar = oqish()
    topildi = False
    for i, k in enumerate(kitoblar):
        if k["nomi"].lower() == nomi.lower():
            print(f"{i} | {k['nomi']} | {k['narxi']} | {k['soni']}")
            topildi = True

    if not topildi:
        print("Kitob topilmadi.")


def sotib_olish(ID):
    kitoblar = oqish()

    if 0 <= ID < len(kitoblar):
        if kitoblar[ID]["soni"] > 0:
            kitoblar[ID]["soni"] -= 1

            if kitoblar[ID]["soni"] == 0:
                kitoblar.pop(ID)

            yozish(kitoblar)
            print("Sotib olindi!")
        else:
            print("Bu kitob qolmagan!")
    else:
        print("ID noto‘g‘ri!")
