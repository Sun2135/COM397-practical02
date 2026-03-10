hours = float(input("how long you worked: "))
rate = float(input("hourly pay rate: "))

if hours > 40:
    overtime = hours - 40
    pay = (40 * rate) + (overtime * rate *1.5)
else:
    pay = (hours *rate)

print("you make: ", pay)
