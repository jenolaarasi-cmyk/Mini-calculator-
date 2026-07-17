
a=int(input("A:"))
b=int(input("B:"))
user=( input("add/sub/mul/div/mod/expo:"))
if (user=="add"):
    print(a+b)
elif(user=="sub"):
    print(a-b)
elif(user=="mul"):
    print(a*b)
elif(user=="div"):
    print(a/b)
elif(user=="mod"):
    print(a%b)
elif(user=="expo"):
    print(a**b)
else:
    print("invalid operation")
  
