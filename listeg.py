k = [4,5,6,'vipin','sonu','ravi',44,66,45,76,'ravi',34.4,'A',True]
# k.remove('vipin')
# print(k)
# k.append('nishuaaaa')
# print(k)
# k.insert(0,'vipin')
# print(k)
n = int(input('Enter the size of delete elements: '))
for i in range(0,n):
    a = eval(input('Enter the element: '))
    k.remove(a)
    print(k)
    