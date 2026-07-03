n  = int(input("n = "))

sonlar = []

for i in range(1,n+1):
    son = int(input(f"{i}-sonni kiriting: "))
    sonlar.append(son)
count = 0

for i in sonlar:
    if i % 2 == 0:
        count+=1


print(f"Lista ichida {count} ta juft son bor!")