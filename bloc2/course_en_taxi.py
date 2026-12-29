hour = int(input("entre l'heure actuel : "))
prix = float(input("entre le prix de compteur : "))

if prix > 0 :
    if hour < 0 or hour >= 24 :
        print("Entre une heur valid")
    elif hour >= 20 or hour < 6 :
        print(f"Le prix est : {(prix * 1.5):.2f}")
    else :
        print(f"Le prix est : {prix:.2f}")

else :
    print("Verifier le prix")
