num = 0
tot = 0.0

while True :
    val = (input('Enter a number please: '))
    if val == 'done' :
        break
    try:
        fval = float(val)
    except:
        print('Invalid input please enter a proper number')
        continue
    print(val)
    num = num + 1
    tot = tot + fval
    
print('All Done')
print(num , tot , tot/num)
    
    
    


 
       

