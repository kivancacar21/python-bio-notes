#Lists are mutable and we can add members with append func. Changes variable unlike strings

# animals = list()
# animals.append(21)
# #print(animals) Yalnızca ['crow'] çıktısı veriyor
# animals.append((31))
# animals.append(42)
# #print(animals)
# #print(31 in animals)
# animals.sort() #numara olduğu için hata verdi , onu da stringe çevirelim
# #print(animals[2])


#BUILT IN FUNCTIONS IN LISTS (listteki stringleri numaralara çevirdim)
#print(len(animals))
#print(max(animals))
#print(sum(animals))


#WHILE LOOPTA HAMMALİYE YAPMADAN ÖNCEDEN YAPTIĞIMIZ ORTALAMA HESAPLAMA 
# normlist = list()
# while True:
#     inpnum = input('Enter a number please:')
#     if inpnum =='done':
#         break
#     sayi = float(inpnum)
#     normlist.append(sayi)
    
# avg = sum(normlist)/len(normlist)
# print('Average of entered numbers are:', avg)


# =============================================================================
# BIOLOGY APPLICATION
# =============================================================================

genexp = list()
while True:
    expval = input('Please enter a gene expression value in TPM:')
    if expval == 'done':
        break
    try:
        expval = float(expval)
        genexp.append(expval)
    except:
        print('Invalid input please enter a proper value!')
        continue

avg = sum(genexp)/len(genexp)

print('Average:', avg, 'TPM') 
print('Max:', max(genexp), 'TPM') 
print('Min:', min(genexp), 'TPM')













    