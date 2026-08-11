#SIMPLE FILE HANDLING EXAMPLE

#xdosya = open('mbox.txt')
#for satırlar in xdosya:
#   print(satırlar)

    
#COUNTING LINES IN A FILE

#fhand = open('mbox.txt')
#sayaç = 0
#for line in fhand :
#    sayaç = sayaç +1
#print('Line sayısı:', sayaç)


#READING WHOLE FILE

#xfile = open('mbox-short.txt')
#sinp = xfile.read()
#print(len(sinp))
#print(sinp[:66])


#SEARCING THROUGH A FILE

#fhand = open('mbox-short.txt')
#for line in fhand :
#    if line.startswith('From:'):
#        print(line.rstrip()) #rstrip ile satırınki dışında printin eklediği \n i kaldırıyoruz

#continue ile aynısını yapabiliriz istenmeyenleri skipleyerek

#fhand = open('mbox-short.txt')
#for line in fhand :
#    line = line.strip()
#    if not line.startswith('From:'):
#        continue
#    print(line)

#Ayrıca bir stringin o linelarda olup olmadığını sorgulayarak da yapabiliriz
#fhand = open('mbox-short.txt')
#for line in fhand :
#    line = line.strip()
#    if not 'From:' in line:
#        continue
#    print(line)


#PROMPT FOR FILE NAMES AND GETTING INPUT

#fname = input('Enter the file name:')
#fhand = open(fname)
#count = 0
#for line in fhand:
#    if line.startswith('Author:'):
#        count = count + 1
#print('There were', count, 'lines that starts with Author: in', fname)                    

#Bad file name varsa bunu try except ile halledebiliriz

# import sys #quit i tanımadı anlayamadım

# fname = input('Enter the file name:')
# try:
#     fhand = open(fname)
# except:
#     print('Please enter a proper file name:', fname, 'does not exist')
#     sys.exit() #quit veya exit name error dan çalışmadığı için böyle yaptım
    
# count = 0
# for line in fhand:
#     if line.startswith('Author:'):
#         count = count + 1
# print('There were', count, 'lines that starts with Author: in', fname)


# =============================================================================
# BIOLOGY APPLICATION
# =============================================================================

import sys

fname = input('Please enter a file name:')
if len(fname) < 1:
    fname = 'sequences.txt' #I wrote down some line of sequences in it
try:
    fhand = open(fname)
except:
    print('Please enter a proper file name:', fname, 'does not exist')
    sys.exit() #I used quit first but this is more convenient

counts = dict()    

for seqlines in fhand:
    if seqlines.startswith('>'):
        continue
    seqlines = seqlines.rstrip()
    for nucleotides in seqlines:
        counts[nucleotides] = counts.get(nucleotides,0) + 1

contGC = ((counts.get('G',0) + counts.get('C',0))/sum(counts.values()))*100
print('The GC content of this sequence is:', contGC)

        

    

    



    
    
    












        

    