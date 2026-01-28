principle = 0
rate = 0
time = 0

while True:
    principle = float(input("Enter the principal amount: "))
    if principle <= 0:
        print("Principal cannot be zero or less than zero")
    else:
        break

while True:
    rate = float(input("Enter the rate: "))
    if rate <= 0:
        print("Rate cannot be zero or less than zero")
    else:
        break

while True:
    time = float(input("Enter the time in years: "))
    if time <= 0:
        print("Time cannot be zero or less than zero")
    else:
        break

total = principle * (1 + rate / 100) * time

print("Principal:", principle)
print("Rate:", rate)
print("Time:", time)
print(f"Balance after {time} years: {total:.2f}")
