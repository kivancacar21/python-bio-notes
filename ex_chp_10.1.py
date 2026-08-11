#Write a program to read through the mbox-short.txt and figure out the distribution 
#by hour of the day for each of the messages. You can pull the hour out from
# the 'From ' line by finding the time and then splitting the string a second time using a colon.

#From stephen.marquard@uct.ac.za Sat Jan  5 09:14:16 2008

#Once you have accumulated the counts for each hour, print out the counts, sorted by hour as shown below.


fname = input("Enter file:")
if len(fname) < 1:
    fname = "mbox-short.txt"
fhandle = open(fname)
counts = dict()
tmp = list() #temporary list we'll use when sorting

for lines in fhandle:
    lines = lines.rstrip()
    if not lines.startswith('From'):
        continue
    if ('From:') in lines:
        continue
    words = lines.split()
    hours = words[5]
    exacthours = (hours[:2]) #With this way we can get the exact hour which has 2 digits
    counts[exacthours] = counts.get(exacthours, 0) + 1 #Dict with how many hours how many times

for k,v in counts.items():
    tmp.append((k,v))
    tmp = sorted(tmp)
    
for k,v in tmp[:6]: #We decide how many tuples to show
    print(k,v)
    
    



    



    

    
    
    
    
        
    
    
    
    
    

    
    
    
