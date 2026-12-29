note = float(input("Entre une note : "))

if note >= 0 and note <= 20 :
    if note >= 16 :
        print("Très bien")
    elif note >= 14 :
        print("bien")
    elif note >= 12 :
            print("Assez bien")
    elif note >= 10 :
            print("Passable")
    else :
          print("Non Admis")
else :
      print("Note invalide")