# < > >= <= !=
# and or not
print("Не вбивайте будь ласка uwu")
a,b=map(int,input().split()); print(a if a>b else b if b>a else "a==b")
a,b,c = map(int,input().split())
# if a>b:
#     if a>c:
#         print("a")
#     elif a<c:
#         print("c")
#     else:
#         print("b")
# elif b>a:
#     if b>c:
#         print("b")
#     elif b<c:
#         print("c")
#     else:
#         print("b==c")
# else:
#     print("a==b == c")

if a>b and a>c:
    print(a)
elif b>a and b>c:
    print(b)
elif c>a and c>b:
    print(c)
else:
    print("a==b==c")

#
# for i in range(1,12):
#     if i%2==0:
#         print(i)

suma = 0
a = int(input())
for i in range(1, a+1):
    suma=suma+i
