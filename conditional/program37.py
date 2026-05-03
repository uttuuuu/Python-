"""
@ Below 0°C → "Freezing Cold"
@ 0°C to 10°C → "Very Cold "
@ 10°C to 20°C → "Cold "
@ 20°C to 30°C → "Pleasant "
@ 30°C to 40°C → "Hot "
@ Above 40°C → "Very Hot "
"""
t= int(input("tell your temperature:"))

if t<0:
    print("Freezing Cold")
elif 0 <= t < 10:
    print("Very Cold")
elif 10 <= t < 20:
    print("Cold")
elif 20 <= t < 30:
    print("Pleasant")
elif 30 <= t < 40:
    print("hot")
else:
    print("Temperature is very hot")
