

# Nombre pair ou impair

print("--1----------------------")

num = int(input("entre un nombre :"))
if num % 2 == 0 :
    print(num, " est un nombre pair")
else :
    print(num, " est un nombre impair")    

print("--2----------------------")

#if the condition is True at if, the program doesn't check the next elif
note = 16
if note >= 14:
    print("bien")
elif note >= 10:
    print("passable")
else:
    print("non admis")

#--------------------------------
print("--3----------------------")

print(17 >= 18)  #false
print(18 >= 18)  #True (greater or equal)
print(19 >= 18)  #True (19 greater)

#--------------------------------
print("--4----------------------")
print(note >= 0 and note <= 20)
print(note <= 0 and note >= 20)
