#DAY 4
#STACK (LIFO)
# 1 INSERT ELEMENT IN STACK
s=[]
s.append(10)
s.append(20)
s.append(30)
s.append(40)
print(s)

# 2 pop element
print("before pop",s)
s.pop()
print("after pop",s)

# 3 peek / top element(show top element without removing it)
print("top element",s[-1])

# 4 is empty
# eg 1
print(s)
if len(s)== 0:
    print("empty")
else:
    print("not empty")
#eg 2
a=[]

if len(a)==0:
    print("empty")
else:
    print("not empty")
    
# 5 reverse a string in a stack
x="hello"

stack=[]

for i in x:
    stack.append(i)
print(stack)

rev=""
while stack:
    rev+=stack.pop()
print(rev)

#6 valid paranthesis

x="{[()]}"
stack=[]

d={
   ")":"(",
   "]":"[",
   "}":"{"
   }

for i in x:
    if i in "({[":
         stack.append(i)
    else:
        if not stack or stack[-1]!=d[i]:
            print("invalid")
            break
        stack.pop()
    
else:
    if not stack :
        print("valid")
    else:
        print("invalid")
        
#7 nxt greater element

a=[4,5,2,10]  

for i in range (len(a)):
    found=False
    for j in range(i+1,len(a)):
        if a[j]>a[i]:
            print(a[j],end=",")
            found=True
            break
    if not found:
        print(-1)
        
# 8 remove consecutive dup elements
a="abbaca"
stack=[]
for i in a:
    if stack and stack[-1]==i:
        stack.pop()
    else:
        stack.append(i)
print("".join(stack))

#9 small element in stack
a=[1,2,3,4,5]
minn=a[0]

for i in a:
    if i < minn:
        minn=i
print(minn)

#10 stack using linked list
class node:
    def __init__(self,data):
        self.data=data
        self.next=None
        
top=None

new_node=node(10)
new_node.next=top
top=new_node

new_node=node(20)
new_node.next=top
top=new_node

new_node=node(30)
new_node.next=top
top=new_node

temp=top
while temp:
    print(temp.data)
    temp=temp.next

