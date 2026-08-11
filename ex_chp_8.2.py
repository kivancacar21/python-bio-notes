fname = input("Enter file name: ") #for mbox-short.txt file
fh = open(fname)
count = 0
senderlist = list()

for lines in fh:
    lines = lines.rstrip()
    if not lines.startswith('From'):
        continue
    splines = lines.split()
    if len(splines) > 2 : # if len(splines) < 3 + continue also works
        count = count + 1
        sender = splines[1]
        senderlist.append(sender)
        
for people in senderlist:
    print(people)
print("There were", count, "lines in the file with From as the first word")

#Code worked successfully with printing the list of senders