# largest_no = -1
# no_count = 0
# no_sumtotal = 0
# print('At the beginning' , largest_no)

# for the_no in [12,37,52,98,21,77] :
#     if the_no > largest_no :
#         largest_no = the_no
#     print(largest_no , the_no)
#     no_count = no_count + 1
#     no_sumtotal = no_sumtotal + the_no
    
# print('In the end' , largest_no)
# print('By the way total number count is:', no_count)
# print('Also sum of these is:', no_sumtotal)    

# smallest_no = None
# print('At the beginning its none')

# for val in [31,21,89,66,41,54] :
#     if smallest_no is None :
#         smallest_no = val
#     elif val < smallest_no :
#         smallest_no = val
#     print(smallest_no , val)    

# print('In the end the smallest value found as:', smallest_no)           


# =============================================================================
# BIOLOGY APPLICATION                 
# =============================================================================

# Aynı döngüyle bir DNA dizisindeki en uzun "GC stretch"i bul
# Yani kaç tane ardışık G veya C var maksimum 
# "ATGCTAGCATGCGGGCCCATGATGTTAAGCTAGCTAATGATGATGATG" #first tried this

dna ="ATGCCC" #Just random example seq. , tried 2 sequences that one of them ends with stretch
largestGC = 0
gcStretchlist = list()

for base in dna:
    if base in ('G','C'):
        largestGC = largestGC+1
    elif base in ('A','T') and largestGC !=0 : #Just wanted not to add if stretch length is 0
        gcStretchlist.append(largestGC)
        largestGC = 0
        continue

#if not gcStretchlist != [] or largestGC == gcStretchlist[len(gcStretchlist)-1]:
    #gcStretchlist.append(largestGC) #Not properly works
if largestGC > 0:
    gcStretchlist.append(largestGC)
    
print('Largest GC stretch found in this sequence is:', max(gcStretchlist))














