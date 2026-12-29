
InputSec = int(input("Entre durée en secondes : "))
hour = InputSec // 3600
mod =InputSec % 3600
min =mod // 60
sec = mod % 60

print(f"{hour} h {min:0>2} min {sec:0>2}")