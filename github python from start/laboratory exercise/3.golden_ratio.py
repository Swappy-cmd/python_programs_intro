list = [0, 1] 
glist=[]
n = 10  
for i in range(0, n):  
    list.append(list[i] + list[i+1])
    if i!=0:
        glist.append(list[i+1]/float(list[i]))
print("Fibonacci sequence:", list)
print("Approximate Golden Ratio:", glist)