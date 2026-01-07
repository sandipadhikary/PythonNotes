n = int(input("Enter any number :"))
for i in range (1, n+1):
    if i==5:
        continue
    if i==8:
        break
    print("This is ", i)
    i=i+1