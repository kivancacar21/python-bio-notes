# Write a program to read through the mbox-short.txt and figure out who has 
#sent the greatest number of mail messages. The program looks for 'From ' lines 
#and takes the second word of those lines as the person who sent the mail. 
#The program creates a Python dictionary that maps the sender's mail address 
#to a count of the number of times they appear in the file. After the dictionary is produced,
# the program reads through the dictionary using a maximum loop to find the most prolific committer.


fname = input("Enter file:")
if len(fname) < 1:
    fname = "mbox-short.txt"
fhandle = open(fname)
counts = dict()
maxcommitter = None
maxcount = None

for lines in fhandle:
    if not lines.startswith('From'):
        continue
    if lines.startswith('From:'):
        continue
    slines = lines.split()
    committer = slines[1]
    counts[committer] = counts.get(committer , 0) + 1

for committer,counts in counts.items():
    if maxcount is None or counts > maxcount:
        maxcommitter = committer
        maxcount = counts
print(maxcommitter,maxcount)        

    
    

