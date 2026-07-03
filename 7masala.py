n = int(input("n = "))

sonlar = []

for i in range(1,n+1):
    son = int(input(f"{i}-sonni kiriting: "))
    sonlar.append(son)

print("Manfiy sonlar: ")
for i in sonlar:
    if i < 0:
        print(i)