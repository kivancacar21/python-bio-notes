import sys

score = input("Enter Score: ")
try :
    tval = float(score)
except : 
    tval = -1 

if tval <0.0 :
    print("Please enter a proper score or not a string bro")
    sys.exit()
elif tval > 1.0 :
    print("Please enter a score between the rng bro")
    sys.exit()
    
if tval >= 0.9 :
    print("A")
elif tval >= 0.8 :
    print("B")
elif tval >= 0.7 :
    print("C")
elif tval >= 0.6 :
    print("D")
elif tval < 0.6 :
    print("F")    
    