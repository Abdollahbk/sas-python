
#--Factorielle------------------

# def factorielle(n) :
#     for i in range(1,n) :
#          n=i*n
#     return n
# print(factorielle(5))

#--Carre_parfait------------------

# def est_carre_parfait(nombre) :
#      i = 0
#      for i in range(nombre) :
#         if i * i != nombre :
#             i+=1
#         elif i * i == nombre :
#             return True
#         else :
#           return False
# print(est_carre_parfait(49))
# print(est_carre_parfait(50))
#------------------------------------------
# def est_carre_parfait(nombre) :
#      for i in range(1, nombre) :
#         if i * i == nombre:
#             return True
#         else :
#           i+=1
        
# print(est_carre_parfait(49))
# print(est_carre_parfait(50))

def est_carre_parfait(nombre) :
    i=0
    while i*i != nombre :
        if i != nombre :
         i+=1
        else :
            return False
    return True

print(est_carre_parfait(49))
print(est_carre_parfait(50))
print(est_carre_parfait(81))
print(est_carre_parfait(55))