#While la da yapılıyo index < len(obst) şeklinde yapıp devam ederek

# obst = 'watermelon'

# for letter in obst :
#     print(letter)

#İçinde bi harften kaç tane var ?

# fruit = 'strawberry'
# count = 0
# for letter in fruit:
#     if letter == 'r' :
#         count = count + 1
# print(count)


#Slicing operator de 2. sayı 'Up to but not including'
#Ve aynı zamanda bu numaralardan 1. sini koymazsak en baştan alıyo
#2. yi koymazsak en sonuna kadar alıyo, ikisini de koymayıp yalnız (:) hepsini alıyo

# a = 'Furkan'
# b = 'Erdem'

# cut = a + ' ' + b
# print(cut.lower())
# print(cut[4:9])

#in for checking whether a string is in another string

# if 'Fur' in cut:
#     print('yes it is')
# else :
#     print('its not in this string')
    
#Some string functions

# newcut = cut.replace('Erdem', 'Emred') 
# print(newcut) 

# data = 'kacakninja01@hotmail.com'
# startpos = data.find('@')
# print(startpos)
# endpos = data.find('.')
# print(endpos)
# host = data[startpos+1 : endpos]
# print(host)      
    

# =============================================================================
# BIOLOGY APPLICATION
# =============================================================================

dna = 'CTAGCATGTAGC' #random

startcodon = dna.find('ATG')
print(startcodon)  #output : 5
#so we know that start codon has 3 nucleotides   
print(dna[startcodon:startcodon + 3]) #We found it

#now maybe we can count the number of nucleotides
countG = 0
countA = 0
countT = 0
countC = 0

for base in dna:
    if base == 'G':
        countG = countG + 1 
    elif base == 'A':
        countA = countA + 1
    elif base == 'T':
        countT = countT + 1 
    elif base == 'C':
        countC = countC + 1 
        
print('There are', countG,'G', countA,'A', countT,'T', countC,'C bases in this sequence')

    












