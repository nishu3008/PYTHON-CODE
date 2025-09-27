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


