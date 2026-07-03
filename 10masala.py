n = int(input("n = "))
sonlar = []

for i in range(1,n+1):
    son = int(input(f"{i}-son = "))
    sonlar.append(son)

qidirilgan_son = int(input("Sizga kerakli son: "))


if qidirilgan_son in sonlar:
        print(f"Siz qidirgan son  bor!")

else:
        print("Qidirilgan son yo'q")