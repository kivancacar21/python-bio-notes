#counts = dict()
#names = ['kerem' , 'kıvanç' , 'kerem' , 'tayyar' , 'furkan' , 'tayyar']
#names.append('kerem') #We can make additions to list after declaring it

#for name in names:
#    if name not in counts:
#        counts[name] = 1
#    else :
#        counts[name] = counts[name] + 1
#print(counts)


#get() and default value 0 for checking whether the values are in dicts

#for name in names: 
#    counts[name] = counts.get(name , 0) + 1 #*****!!!!!   
#print(counts)


#Counting words in a line practice

# counts = dict()
# line = input('Enter a line of text please:')
# print('The line is :', line)

# words = line.split()
# print('Words are' , words)

# for word in words:
#     counts[word] = counts.get(word , 0) + 1
# for key in counts:
#     print(key, counts[key])
    
#We can get the list of keys , values and items(both) by .keys , .items(returns a tuple) , .values


# =============================================================================
# BIOLOGY APPLICATION
# =============================================================================

counts = dict()
dna = input('Please enter the sequence:') #I will put "ATGCGGAATTCGCTAGCATGCATGC" here
for bases in dna:
    counts[bases] = counts.get(bases,0) + 1
for base in counts:
    print(base,':',counts[base])
    
totalGC = counts.get('G',0) + counts.get('C',0)
totalcont = len(dna)
    
print('Total:',(totalGC/totalcont)*100,'percent') # output : 'Total : 52.0 percent'
#We calculated GC content

    
    


    
    
    

    
    
    
    
    
    
    
    
    
    
    
    
    
    


