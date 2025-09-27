k = [4,5,6,7,8]
m=[]
m2=[]

for j in k:
    c=0
    for i in range(1,j+1):
        if(j%i==0):
            c+=1
    if(c==2):
                m.append(i)
    else:
                m2.append(i)
print(m)
print(m2)