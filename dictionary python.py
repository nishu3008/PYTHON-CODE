'''import pandas as pd
d ={'id':[123,231,321],'Name':['Nishu','Mansi','Sushma'],'Age':[20,22,21],'City':['Noida','Delhi','Sitamarhi']}

df=pd.Dataframe(d)
print(df)'''



#dictionary comprehension



#nested dictionary
'''d={'person':{'id':1234,'name':'Nishu','age':20,'city':'Noida'},
   'person2':{'id':2314,'name':'Sushma','age':22,'city':'Delhi'}
   'person3':{'id':3124,'name':'Mansi','age':21,'city':'Punjab'}
   }
d['person']['name']='Sikha'
print(d)'''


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


