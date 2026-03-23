class Tree():
    def __init__(self,x):
        self.data = x
        self.left= None
        self.right = None

def in_order(root):
    if root:
        if root.left:
            in_order(root.left)
        print(root.data)
    
    if root.right:
        in_order(root.right)

def insert(root,key):
    if root == None:
        return Tree(key)
    if key < root.data:
        root.left = insert(root.left,key)
    
    else:
        root.right = insert(root.right,key)
    
    return root

def delete(root,key):
    if root == None:
        return root
    if key < root.data:
        root.left = delete(root.left,key)
    
    elif key > root.data:
        root.right = delete(root.right,key)
    
    else:
        if root.left is None and root.right is None:
            return None
        elif root.left is None:
            temp = root.right
            root =None
            return temp
        
        elif root.right is None:
            temp = root.left
            root = None
            return temp

        temp = minValueNode(root.right)
        root.data = temp.data
        root.right = delete(root.right,temp.data)
    return root

def minValueNode(node):
    curent = node 
    while curent.left is not None:
        curent = curent.left

    return curent

u1 = int(input("How many nodes do you want in the tree? "))
root = None

for i in range(u1):
    x = int(input("What is this Node's Value? : "))
    root = insert(root,x)

print("BTS : Before Deletion : ")

in_order(root) 

u2 = int(input("What Number Would You Like To Delete? : "))
root = delete(root,u2)

print("BTS : After Deletion : ")
in_order(root)