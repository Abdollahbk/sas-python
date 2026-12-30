num1 = int(input("Entre premier nombre : "))
num2 = int(input("Entre deuxiem nombre : "))

if (num1>0 and num2 >0) or (num1<0 and num2 <0)  :
    print("Le nombre est positive !")
elif (num1>0 and num2 <0) or (num1<0 and num2 >0) :
    print("Le nombre est négative !")

elif num1 == 0 or num2 == 0 :
    print("Le nombre est nul !")
else :
    print("Non valide!")