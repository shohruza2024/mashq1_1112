#1-misol
juft_kvadrat = tuple(x for x in range(1, 21) if x % 2 == 0)
print(juft_kvadrat)

#2-misol
uchga_karra = tuple(x for x in range(1, 50) if x % 3 == 0)
print(uchga_karra)

#3-misol
roy = ['Aziza', 'Shirin', 'Shohruza']
print(roy)

t = (tuple(roy))

uzunlik = tuple(len(x) for x in roy)
print(uzunlik)

#4-misol
juft_yigindi = tuple(x for x in range(11, 2 ,99) if x % 2 == 0)
print(juft_yigindi)

#5-misol
sozlar = ["python", "tuple", "set", "loop"]

natija = tuple(s[0] for s in sozlar)
