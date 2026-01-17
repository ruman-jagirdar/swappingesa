import sys
if len(sys.argv)==3:
    script_name=sys.argv[0]
    a=sys.argv[1]
    b=sys.argv[2]
else:
    a=10
    b=20
print("before swap a=",a)
print("before swap b=",b)


temp=a
a=b
b=temp

print("after swap first num=",a)
print("after swap second num=",b)

