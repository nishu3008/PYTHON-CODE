'''s={3,4,5,'nishika',54,43,32,43,74,56}
s2={7,4,8,'nishu',43,'nishika',32,5,56,74}
#s4 = s.difference(s2)#returns new set, doesn’t change original
s4=s.difference_update(s2) #updates original set by removing common elements.
print(s4)'''


b=(4,5,6,'nishu','kumari','sikha',4,5,990)

'''b[6]='nishua'
print(a)''' # updation is not possible in tuple

#print(a[-3:-7:-1])  #slicing possible

del b
print(b)  #tuple can be deleted





