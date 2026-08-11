hrs = input("Enter Hours:")
h = float(hrs)
payrate = float(input("Enter your payrate:"))

if h<=40 :
    print(h*payrate)
else :
    print((40*payrate)+((h-40)*(payrate*1.5)))
    