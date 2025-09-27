'''for i in range(0,5):
    for j in range(0,i+1):
        print("*",end=" ")
    print()'''

'''s={3,4,5,6,'ravi','sonu','ravi',66,3,4,33}
s1={'nishu',3,4,'sikha','ravi','sonu'}'''
# print(s.union(s1))
# print(s.intersection(s1))
# print(s.difference(s1))
#print(s1.difference(s))
# print(len(s))
#print(s.issubset(s1))
#print(s.issuperset(s1))
#print(s.isdisjoint(s1))
#print(s1.issubset(s))
#print(s1.issuperset(s))

#print(s.symmetric_difference(s1)) # element similar to s1 will be removed and give output to union of dissimilar elemts of s and s1


'''k={4,5,6,'nishu','kumari',22,44}
k.discard('nishu')#ignor
print(k)'''

'''k={4,5,6,'nishu','kumari',22,44}
k2={'nishika','shah',66,33}#disjoint
print(k.isdisjoint(k2))'''


#k={4,5,6,'nishu','kumari',22,44}
#k2={'nishika','shah',66,33}
'''k.update(k2)
print(k)'''
#k3=k.union(k2)
#k.add("nishuaaaaa")
#k.remove("nishu")
#print(k)

'''x=int(input("enter the size of sets"))
s=set()
for i in range(0,x):
    a=eval(input("enter the value"))
    s.add(a)
print(s)'''


'''k={4,3,5,'NISHIKA','NISHUAAA',44,33}
k.pop()
print(k) #randomly remove any element'''




'''a={1,2,3}
b={3,4,5}
print(a.issubset(b))
print(a.issuperset(b))
print(a.isdisjoint(b))'''




a={3,4,5,'nishika',54,32,43}
#t=list(a)# typecast set into list bnega
#b=set(a)#list to set again
s2=set()
s2=a.copy()
print(id(s2))
print(id(a))


