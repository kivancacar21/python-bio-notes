# def greetings(selam) :
#     if selam == ('tr') :
#         print('Merhaba')
#     elif selam == ('esp') :
#         print('Hola')
#     else :
#         print('GET OUTT!!')
        
# def add3(a, b, c) :
#     addition = a+b+c
#     return addition
        
        
# greetings('esp')

# x = add3(22, 7, 78) + 31
# print(x)


# =============================================================================
# BIOLOGY APPLICATION
# =============================================================================

# add3 yerine gc_icerik(dizi) yaz: G ve C sayısını bulup yüzde döndürsün

cDNA = list()

def nucleotide_complementer(base) :
    if base == ('G'):
        return 'C'
    elif base == ('C'):
        return 'G'
    elif base == ('T'):
        return 'A'
    elif base == ('A'):
        return 'T'
    else:
        print('Please enter a valid base!')
        
# print(nucleotide_complementer(input('Please enter a single base with highercase:')))


while True:
    nbase = input('Please enter a nucleotide base:')
    if nbase == 'done':
        break
    elif nbase not in ('A','T','G','C'):
        print('Please enter a proper,single nucleotide base')
        continue
    cbase = nucleotide_complementer(nbase)
    cDNA.append(cbase)

cDNA = ''.join(cDNA) #For making it a linear string    
print(cDNA) #We made a complementary dna seq with entering the bases of the template

def gc_content(seq):
    countGC = dict()
    totbase = len(seq)
    totGC = 0
    for bases in seq:
        if bases not in ('G','C'):
            continue
        countGC[bases] = countGC.get(bases , 0) + 1
    totGC = countGC.get('G',0) + countGC.get('C',0)
    percentGC = (totGC/totbase)*100
    return percentGC

print('The GC content in this cDNA seq is:', gc_content(cDNA),'percent')

       

    

 
       

