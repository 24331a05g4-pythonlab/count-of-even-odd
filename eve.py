n=int(input("Enter n value:"))
evenCount=0
oddCount=0
'''
for i in range(2,n+1,2):
    print("Even number:",i)
    evenCount=evenCount+1
    
for i in range(1,n+1,2):
    print("Odd number:",i)
    oddCount=oddCount+1
    
print("Even number count :",evenCount)
print("Odd number count:",oddCount)
'''
for i in range(1,n+1,1):
    if i%2==0 :
       print("Even number:",i)
       evenCount=evenCount+1
    else:
        print("Odd number:",i)
        oddCount=oddCount+1
print("Even number count :",evenCount)
print("Odd number count:",oddCount)
