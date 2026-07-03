n = int(input("n = "))

sonlar = []

for i in range(1, n+1):
    son = int(input(f"{i}- son = "))

    sonlar.append(son)

max = sonlar[0]

for i in sonlar:
    if max < i:
        max = i


print(f"ENg katta son: {max}")