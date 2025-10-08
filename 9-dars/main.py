for i in range(1, 21):
    if i % 2 != 0:
        print(i)

yigindi = 0

for i in range(5):
    son = int(input(str(i + 1) + "-sonni kiriting: "))
    yigindi = yigindi + son

print("Yig‘indi:", yigindi)

matn = input("Matn kiriting: ")
unlilar = "ABDUJALIL"

for harf in matn:
    if harf in unlilar:
        print(harf)

son = int(input("Son kiriting: "))
faktorial = 1

for i in range(1, son + 1):
    faktorial = faktorial * i

print("Faktorial:", faktorial)

royxat = [4, -3, 7, 0, -1, 9, -5, 2]

for son in royxat:
    if son > 0:
        print(son)