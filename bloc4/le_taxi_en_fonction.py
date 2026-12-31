

def prix_course(compteur, heure) :
    if compteur > 0 :
        if heure < 0 or heure >= 24 :
            return "Entre une heur valid"
        elif heure >= 20 or heure < 6 :
            return compteur * 1.5
        else :
            return compteur

    else :
        return "Verifier le compteur"

print("Le prix est ",prix_course(10, 19)) 
print("Le prix est ",int(prix_course(10, 20))) 
print("Le prix est ",int(prix_course(10, 5))) 
print("Le prix est ",prix_course(10, 10))

# assert prix_course(10, 19)  == 10
# assert int(prix_course(10, 20)) == 15
# assert int(prix_course(10, 5))  == 15
# assert prix_course(10, 10) == 10
# print("Bien")