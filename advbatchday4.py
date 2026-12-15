"""l=[5,6,7,11,8,9,10,17]
temp=l[0]
for i in range(len(l)-1):
  l[i]=l[i+1]
l[len(l)-1]=temp
print(l)
"""
"""l=[5,6,7,11,8,9,10,17]
temp=l[len(l)-1]
for i in range(len(l)-1,0,-1):
  l[i]=l[i-1]
l[0]=temp
print(l)
"""
"""l=[5,6,7,11,8,9,10,17]
k=int(input())
temp=l.index(k)
for i in range(temp,-1,-1):
    if(i==0):
        l[i]=k
    else:
        l[i]=l[i-1]

print(l)
"""
"""stack

def push(n,l,top):
    l.append(n)
    top+=1
    return top

def pop(l,top):
    if top == -1:
        print("Stack is empty")
    else:
        print(l[top])
        top-=1
    return top

def seek(l,top):
    if top == -1:
        print("Stack is empty")
    else:
        print(l[top])

def display(l):
    if len(l)==0:
        print("Stack is empty")
    else:
        for i in range(top,-1,-1):
            print(l[i],end=" ")
        print()

def peak(top):
    print(top)
def remove(n,top,l):
    y=l.index(n)
    for i in range(y,len(l)):
        if(i==len(l)-1):
            l[i]=n
        else:
            l[i]=l[i+1]
    print(n)
    top-=1
    return top
    
            

l=[]
top=-1

n=int(input("enter number of operations "))

for i in range(1,n+1):
    op=int(input("enter the operation(1,2,3,4,5) "))

    if op==1:
        o=int(input("enter a number to push: "))
        top=push(o,l,top)

    elif op==2:
        top=pop(l,top)

    elif op==3:
        seek(l,top)

    elif op==4:
        display(l)

    elif op==5:
        peak(top)

    else:
        print("invalid input")

print(l)
"""


"""def enqueue(n,l,rear):
    l.append(n)
    rear+=1
    return rear
def dequeue(l,front):
    
    print(l[front])
    front+=1
    return front


def display(l,front,rear):
    if len(l)==0:
        print("queue is empty")
    else:
        for i in range(front,rear+1,1):
            print(l[i],end=" ")
        print()


def remove(n,front,l):
    y=l.index(n)
    for i in range(y,-1,-1):
        if(i==0):
            l[i]=n
        else:
            l[i]=l[i-1]
    print(n)
    front+=1
    return front

    
            

def enqueue(n,l,rear):
    l.append(n)
    rear+=1
    return rear

def dequeue(l,front,rear):
    if front>rear:
        print("Queue is empty")
    else:
        print(l[front])
        front+=1
    return front

def display(l,front,rear):
    if front>rear:
        print("Queue is empty")
    else:
        for i in range(front,rear+1):
            print(l[i],end=" ")
        print()

def remove(n,front,rear,l):
    if front>rear:
        print("Queue is empty")
    elif n not in l[front:rear+1]:
        print("Element not found")
    else:
        y=l.index(n)

        for i in range(y,rear):
            l[i]=l[i+1]

        l.pop()
        rear-=1

    return rear

l=[]
front=0
rear=-1

n=int(input("Enter number of operations: "))

for i in range(1,n+1):
    op=int(input("Enter operation (1,2,3,4,5,6): "))

    if op==1:
        o=int(input("Enter number to enqueue: "))
        rear=enqueue(o,l,rear)

    elif op==2:
        front=dequeue(l,front,rear)

    elif op==3:
        display(l,front,rear)

    elif op==4:
        x=int(input("Enter element to remove: "))
        rear=remove(x,front,rear,l)

    elif op==5:
        print("Rear:",rear)

    elif op==6:
        print("Front:",front)
"""
"""#stack using queue
l1=[]
l2=[]

front=0
rear=-1
def push(l1,l2,n,rear):
    for i in l1:
        l2.append(i)
    l1.clear()
    l1.append(n)
    l1.extend(l2)
    rear=len(l1)-1
    return rear
def pop(l1,front):
    if(len(l1)==0):
        print("stack is empty")
    else:
        print(l1[front])
        front+=1
    return front

n=int(input("Enter number of operations: "))

for i in range(1,n+1):
    op=int(input("Enter operation (1,2): "))

    if op==1:
        o=int(input("Enter number to enqueue: "))
        rear=enqueue(l1,l2,o,rear)

    elif op==2:
        front=dequeue(l1,front)
"""        """
#stack using 1 queue
l=[]
front=0
rear=-1
def push(n,l,rear):
    
    l.insert(front,n)
    rear+=1
    return rear
def pop(l,front):
    if(len(l)==0):
        print("stack is empty")
    else:
        print(l[front])
        front+=1
    return front
def display(l,front,rear):
    if(front>rear):
        print("stack is empty")
    else:
        
        for i  in range(front,rear+1):
            print(l[i],sep=",")


n=int(input("Enter number of operations: "))

for i in range(1,n+1):
    op=int(input("Enter operation (1,2): "))

    if op==1:
        o=int(input("Enter number to push: "))
        rear=push(o,l,rear)
    elif op==2:
        front=pop(l,front)
    elif(op==3):
        display(l,front,rear)
    else:
        print("invalid input")
        """

"""l=[]
top=0
def push(l,n):
    l.insert(0,top)
    """
l=[]
r=""
s= "(a+b)*c"
d={'-':1,'+':1,'*':2,'/':2,'^':3}
for i in range(len(s)):
    if(s[i].isalnum()):
        r+=s[i]
    elif(s[i]=='('):
        l.append(s[i])
    elif(s[i]==')'):
        while(s[i]!='('):
            r+=l.pop()
        l.pop(-1)
    elif(not s[i].isalnum()):
        if(s[i]!='^'):
            if(len(l)==0):
                l.append(s[i])
                
            elif(d[s[i]]>d[l[len(l)-1]]):
                l.append(s[i])
            else:
                while(  len(l)>0 and d[s[i]]<=d[l[len(l)-1]]  ):
                    r+=l.pop()
                l.append(s[i])
        else:
            while len(l) > 0 and d[s[i]] < d[l[-1]]:
                r += l.pop()
            l.append(s[i])
for i in range(len(l)):
    r+=l.pop()
print(r)
    
            
        

    



































































