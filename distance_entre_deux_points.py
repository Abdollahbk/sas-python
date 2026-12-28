import math

x1 = float(input("Entre X1 : "))
y1 = float(input("Entre Y1 : "))
x2 = float(input("Entre X2 : "))
y2 = float(input("Entre Y2 : "))

result = math.sqrt(float((x2 - x1)**2 + (y2 - y1)**2))
# result = math.sqrt(int(math.pow(x2 - x1) + math.pow(y2 - y1)))
print(f"La distance est {result:.2f}")