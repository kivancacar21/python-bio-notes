#TUPLES ARE IMMUTABLE UNLIKE LISTS

#l = list()
#dir(l)   #'append', 'clear', 'copy', 'count', 'extend', 'index', 'insert', 'pop', 'remove', 'reverse', 'sort'
#t = tuple()
#dir(t)   #'count', 'index'


#TUPLES CAN BE PUT ON THE LEFT HAND SIDE

#(x,y) = (3,5)
#print(x)   # output is 3 , also y = 5


#TUPLES ARE COMPARABLE

#like (0,1,3) > (0,1,2)  #True

#or like ('James', 'Sally', 'Brown') > ('Alisson', 'Sally', 'Becker') #True 
#It begins to check from the left and keep up till it finds the difference


#WE CAN USE sorted() FUNC WITH USING items()

#d = {'a':1 , 'd':31 , 'b':13}
#for k,v in sorted(d.items()):
#    print(k,v) #a 1  \n  b 13  \n  d 31

#Sort by values instead of keys

#d = {'a':10, 'b':3, 'c':22}
#tmp = list()#We create a temporary list for sort them later by their values 

#for k,v in d.items():
#    tmp.append((v,k)) #Makes list of tuples and SWITCHES key value places
#tmp = sorted(tmp, reverse=True)
#print(tmp) # [(22, 'c'), (10, 'a'), (3, 'b')]


#LIST COMPREHENSION: CREATES A DYNAMIC LIST
    #In this case we make a list of reversed tuples and then sort it
    
# d = {'a':10, 'b':3, 'c':22}    
# print(sorted([(v,k) for k,v in d.items()])) 


# =============================================================================
# BIOLOGY APPLICATION 
# =============================================================================

nucleotide_freq = dict()

while True:
    dna_seq = input('Please enter a dna sequence:')
    dna_seq = dna_seq.upper()
    if not set(dna_seq).issubset('ATGC'):
        print('Invalid sequence please enter a valid one!')
        continue
    break

for base in dna_seq:
    nucleotide_freq[base] = nucleotide_freq.get(base,0) + 1
    
maxval = max(nucleotide_freq.values())
minval = min(nucleotide_freq.values())

maxbases = ([b for b,c in nucleotide_freq.items() if c == maxval])
minbases = ([b for b,c in nucleotide_freq.items() if c == minval]) 
#I did this because if we enter a seq that contains same amount of different
#types of nucleotides, we should make a list to demonstrate them all
         
print(sorted([(c,b) for b,c in nucleotide_freq.items()],reverse = True))
print('Max found nucleotide is:', maxbases)
print('Minimum found nucleotide is:', minbases) 


        
        
    









