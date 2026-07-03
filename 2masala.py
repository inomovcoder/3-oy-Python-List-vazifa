n = int(input("n = "))
sonlar = []

for i in range(1, n+1):
    son = int(input(f"{i}- sonni kiriting: "))

    sonlar.append(son)

sum = 0

for i in sonlar:
    sum += i


print(f"Barcha sonlar yig'indisi = {sum}")