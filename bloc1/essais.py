import math

prenom = "Simo"
age = 20
print(prenom, age)
age = 30
print(prenom, age)

print("----exmp2--------------------------")

print("7" + "3")            # deux textes : ils se collent
print(int("7") + int("3"))  # deux nombres : ils s’additionnent
print(float("12.5") + 1)
print(34+55)

print("-------exmp3-----------------------")

age = int(input("Entre Ton âge : "))
print("Votre age apres 3 ans est :",age + 3)

print("-----exmp4-------------------------")

print(17 / 5, 17 // 5, 17 % 5)
print(3 ** 2, math.sqrt(9))

print("-----exmp5-------------------------")

prix = 12.5
print(f"Prix : {prix:.2f} DH")

# Réponse 1 --> 12 : int / "12" : str / 12,5 :float
print(type(12),type("12"),type(12.5))
# Réponse 2 --> print(input("Entre un nomber")*2) Fait duplicé l'entré
print(int(input("Entre un nomber : "))*2)
# Réponse 3 -->
a = 1
b = 2

print(a,b)
c = a
a = b
b = c
print(a,b)
