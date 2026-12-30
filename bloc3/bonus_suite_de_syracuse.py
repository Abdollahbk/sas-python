num = int(input("Entre le nombre de départ : "))
n = 1 

for n in range(n, num):
    if num % 2 == 0 :
        etap = num // n
        print(f"{etap} étapes, Maximum ")
    else :
        mult = num * 3
        print(mult)