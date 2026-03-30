class Tree():
    def __init__(self,x):
        self.data = x
        self.left = None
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

def search(root,key):
    if root.data == key:
        return root
    elif key < root.data and root.left != None:
        return search(root.left,key)
    elif key > root.data and root.right != None:
        return search(root.right,key)
    else:
        return -1 
    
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


u1 = int(input("How many node do you want in the tree? "))
root = None

for i in range(u1):
    x=int(input("What is this node's value? : "))
    root = insert(root,x)
    
in_order(root)

def cont():
    global active
    q1 = input("Would you like to do anything else? : ")
    if q1 == "yes" or q1 == "Yes" or q1 == "Y" or q1 == "y":
        user_choice()
    elif q1 == "no" or q1 == "No" or q1 == "N" or q1 == "n":
        q2 = input("Do you wish to close program? : ")
        if q2 == "yes" or q2 == "Yes" or q2 == "Y" or q2 == "y":
            active = False

        elif q2 == "no" or q2 == "No" or q2 == "N" or q2 == "n":
            user_choice()

    

def user_choice():
    global active,root
    print("Please Select The action you wish to preform :\n-1 Search\n-2 Add\n-3 Delete\n-4 Exit Program")
    user = input("Which option do you wish to select? : ")
    if user == "1" or user == "search" or user == "Search":
        su1 = int(input("What Value would you like to search for? : "))
        key_node = search(root,su1)
        if key_node == -1:
            print("Node value not found")
        else:
            print("Node exists",key_node.data)
        in_order(root)
        cont()
    elif user =="2" or user =="add" or user == "Add":
        au1 = int(input("What Value would you like to add? : "))
        insert(root,au1)
        in_order(root)
        cont()
    elif user == "3" or user == "delete" or user == "Delete":
        du1 = int(input("What Value do you wish to delete? : "))
        root = delete(root,du1)
        in_order(root)
        cont()
    elif user == "4" or user == "exit program" or user =="exit" or user =="Exit Program" or user == " Exit program" or user == "exit Program" or user =="Exit":
        print("Closeing Program . . .")
        active=False
    else:
        print("invalid Choice")
        user_choice()
active = True

while active:
    user_choice()
    