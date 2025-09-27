n = int(input("enter a number"))
i =2
while i <= n-1 :
    if n % i == 0:
        print("PRIME")
        break
        i = i+1
        if i == n:
            print("PRIME")
