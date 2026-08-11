text = "X-DSPAM-Confidence:    0.8475"
startext = (text.find('0')) #We can check with print to what is its index
endtext = (text.find('5')) #But we don't need to because it simply shows the right one
value = text[startext:endtext+1] #And we can simply write our variables which are representing indexes to parse it
numvalue = float(value) #We assigned converted value to different variable
print(numvalue+21) #Otherwise we need to convert it here and do our calculations while it is converted
#But if we assign converted one to strict variable we can play around with it






