
#nested dictionary
#import pandas as pd
'''d={'person1':{'id':1234,'name':'Nishu','age':20,'city':'Noida'},
   'person2':{'id':2314,'name':'Sushma','age':22,'city':'Delhi'},
   'person3':{'id':3124,'name':'Mansi','age':21,'city':'Punjab'}
   }
#d['person1']['name']='Sikha'
df=pd.DataFrame(d)
print(df.t)
#print(d)'''

#example
'''import pandas as pd
marks_list={'Nishu':{'English':76,'Hindi':54,'Science':78,'Social science':67,'Maths':45},
            'Mansi':{'English':80,'Hindi':50,'Science':75,'Social science':87,'Maths':90},
            'Sikha':{'English':98,'Hindi':90,'Science':70,'Social science':75,'Maths':87},
            'Sushma':{'English':99,'Hindi':60,'Science':80,'Social science':80,'Maths':68},
            'Anamika':{'English':98,'Hindi':80,'Science':90,'Social science':88,'Maths':95},
            }
df=pd.DataFrame(marks_list)
print(df)'''


'''h=[]           
for i,j in marks_list.items():
    v=[]
    for s,p in j.items():
        v.append(p)
    n = sum(v)
    h.append(n)
print(marks_list)'''



k = ['gaurav123','1vipin26','ravi674','1290monu']
result = {}

for item in k:
    num = ""
    word = ""
    for ch in item:
        if ch.isdigit():   # if character is number
            num += ch
        else:              # if character is alphabet
            word += ch
    result[num] = word     # store number as key, word as value

print(result)



