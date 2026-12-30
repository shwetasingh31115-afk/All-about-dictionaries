dict={"Codingal":3,"is":2,"best":2,"for":2,"coding":1}
print("The Original dictionary:"+str(dict))
k=int(input("Enter the value which frequency you want to know:"))
res=0
for key in dict:
    if dict[key]==k:
        res+=1
print("Frequency of",k,"is:"+str(res))