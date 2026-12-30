
secret = 37
n = 0
num = 0

while num != secret :
    num = int(input("Entre un nombre : "))
    n=n+1
    if(num > secret) :
        print("trop grand")
    else :
        print("trop petit")
print(f"Bravo, trouvé en {n} essais")
