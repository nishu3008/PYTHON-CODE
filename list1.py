'''k = [ i for i in range(1,11) if i % 2 == 0 ]
print( k )

k = [1,2,3,4,5,6,7,8,9]
p=[i**2 for i in k]
print(k)

k = [1,2,3,4,5,6,7,8,9]
g=[]
g2=[]
[g.append(i) if i%2==0 else g2.append(i) for i in k]
print(g)
print(g2)

k=[33,45,'nishu','nishika',55,66,'sushma']
for i in k:
    if(type(i)==int):
        print(i)


k = [33, 45, 'nishu', 'nishika', 55, 66, 'sushma']
for i in k:
    if (type(i) == str):
         print(i)

k = ['nishu','nishika', 'sushma','mansi','surbhi']
for i in k:#iteration
    if (len(i)>5):
        print(i)'''
#slicing in list

k=[20,30,'nishu','nishika','sushma',78,65,43]
print(k[2:5])




