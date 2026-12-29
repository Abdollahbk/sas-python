
article = input("Entre le nom d'article : ")
prix = float(input("Entre le prix : "))
quantite = int(input("Entre la quantité : "))
remise = int(input("Entre le Remise en %  : "))

print(f"{quantite:.0f} x {article}")
total = prix * quantite
remiseRes = total * (remise/100)
prixRes = total - remiseRes
print(f"Total : {total:.2f}")
print(f"Remise {remiseRes:.2f}")
print(f"A payer {prixRes:.2f}")