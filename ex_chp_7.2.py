# Use the file name mbox-short.txt as the file name

totline = 0.0 
linecount = 0
fname = input("Enter file name: ")
fh = open(fname)
for line in fh:
    if not line.startswith("X-DSPAM-Confidence:"):
        continue
    line = line[20:]
    fline = float(line)
    totline = fline + totline
    linecount = linecount + 1
print('Average spam confidence:', totline/linecount) 


    