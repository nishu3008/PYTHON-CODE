


k=[4,3,2,1,[45,67,87],43,56.78]
k2=[]
k2=k.copy()
k2[4][1]=111  #shallow copy
print(k2)




import copy
k=[4,3,2,1,[45,67,87],43,56.78]
k2=[]  #deep copy
k2=copy.deepcopy(k)
k2[4][1]=111
print(k2)


s = [4,5,6,7,8,9]
k=[for i in s if i%2==0]
