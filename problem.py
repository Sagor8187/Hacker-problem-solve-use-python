# x=str(input("Enter customer name :"))
# y=str(input("Enter product name :"))
# z=int(input("Enter prize :"))
# print("Name :",x)
# print("medicine name :",y)
# print("total price :",z)


# n=int(input())
# if n%2!=0:
#     print("weird")
# else:
#     if 2<=n<=5:
#         print("not weird")
#     elif 6<=n<=20:
#        print("weird")
#     else:
#         print("not weird")
    

# x = int(input())
# for i in range(1,x+1):
#     print(i,end="")


# x = int(input())
# y = list(map(int,input().split()))[:x]
# y =list(set(y))
# y.sort(reverse=True)
# print(y[1])

# student = int(input())

# information = []
# for _ in range(student):
#     name = input()
#     result =float(input())
#     information.append([name,result])

# filters = sorted(set([result for name, result in information]))
# second_low = filters[1]

# second_lowst = [name for name,result in information if result == second_low]

# for name in sorted(second_lowst):
#     print(name)


#new problem

# n = int(input())
# box = {}
# for _ in range(n):
#     inputs = input().split()
#     name =inputs[0]
#     score =list(map(float,inputs[1:]))
#     box[name]=score

# avg_name =input()
# avg= sum(box[avg_name])/len(box[avg_name])
# print(f"{avg :.2f}")


# new problem 


n = int(input())
mylst=[]
for _ in range(n):
    x=input().split()
    operation =x[0]
    arg = x[1:]
    if operation == 'insert':
        mylst.insert(int(arg[0]),int(arg[1]))
    elif  operation == 'print':
        print(mylst)
    elif operation == 'remove':
        mylst.remove(int(arg[0]))
    elif operation == 'append':
        mylst.append(int(arg[0]))
    elif operation == 'sort':
        mylst.sort()
    elif operation == 'pop':
        mylst.pop()
    elif operation == 'reverse':
        mylst.reverse()
