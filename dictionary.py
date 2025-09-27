List = [55, 66, 77, 88]

# Interchanging using indexing
List[0], List[2] = List[2], List[0]   # 55 <-> 77
List[1], List[3] = List[3], List[1]   # 66 <-> 88

print(List)   # Output: [77, 88, 55, 66]

lst = [55, 66, 77, 88]  # initailize the list.....

print( " original list =",lst)

i = 0   # variable for looping  with start of 0
while i < len(lst):      # list work in len of list and len of list exceed loop will stop
    if lst[i] == 55:       # taking the 1ist variable to interchange
        lst[i], lst[2] = lst[2], lst[i]   # swap 55 and 77
    elif lst[i] == 66:
        lst[i], lst[3] = lst[3], lst[i]   # swap 66 and 88
    i = i + 1

print( " swapping list is =",lst)

#negative slicing
k=[2,3,4,'nishu','sushma',34,54,32]
print('slicing is:',k[-3:-8:-2])

k=[44,55,66,77]
k[0],k[2],k[1],k[3] = k[2],k[0],k[3],k[1]
print(k)


d={123:'nishu',231:'sushma',321:'mansi',312:'ritika'} #first parameter humesha key hoti h
print('dict:',d)
print(d.keys())#key+value=item;
print(d.values())
print(d.items())
print(d.get(231))#give/receive the value at key 231
d.pop(231)#delete item at given key i.e231
print(d)
d[321]='nishika'
print(d)
d2={'pin':1213,'contact':6204228789,'bankname':'SBI'}
d.update(d2)
print(d)
