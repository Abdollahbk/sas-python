
sec = int(input("Entre durée en secondes : "))
res = sec // 3600
res2 =sec % 60
print(f"{res} h {res2} min {res2%60}")