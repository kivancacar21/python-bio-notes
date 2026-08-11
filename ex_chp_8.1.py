fname = input("Enter file name: ")
fh = open(fname)
lst = list()
for line in fh:
    line = line.rstrip()
    linelist = line.split()
    for w in linelist:
        if not w in lst: #Bunun yerine her şeyi ekleyip
            lst.append(w)
lst.sort()    #Bu kısımda lst = list(set(lst)) diyip ekstra kelimeleri silebiliriz set fonksiyonuyla 
print(lst)


