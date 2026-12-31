# def double(x):
#     return x * 2

# print(double(4))
# print(double(10) + 1)

# #--------------------------------------

# def double_affiche(x):
#     print(x * 2)

# def double(x):
#     return x * 2

# a = double_affiche(4)
# b = double(4)
# print("a =", a)
# print("b =", b, "et b + 1 =", b + 1)

# #--------------------------------------

# def prix_et_remise(prix):
#     return prix, prix * 0.2

# prix, remise = prix_et_remise(100)
# print(prix, remise)


#--------------------------------------

def double(x):
    return x * 2

assert double(0) == 0
assert double(4) == 8
assert double(-1) == -2
print("tout va bien")

#--------------------------------------
#1 parceque il faut ecririt return a place de print
#2 il donne une probleme sur la resultat de ligne exact

#--3------


note = float(input("Entre une note : "))

def mention(note) :

    if note >= 0 and note <= 20 :
        if note >= 16 :
            return "Très bien"
        elif note >= 14 :
            return "bien"
        elif note >= 12 :
            return "Assez bien"
        elif note >= 10 :
            return "Passable"
        else :
            return "Non Admis"
    else :
        return "Note invalide"

print("Votre mention est ",mention(note))