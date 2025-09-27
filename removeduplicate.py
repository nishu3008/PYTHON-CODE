k= [ 4,5,6,'ravi','sachin',66,77,33,3,'ravi','sachin','ravi']
k2=[]
for i in k:
    if i not in k2:
        k2.append(i)
print(k2)
