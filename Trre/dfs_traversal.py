class Node:
    def __init__(self,data=0,right=None,left=None):
        self.data=data
        self.right=right
        self.left=left

def preorder_trav(root):
    if not root:
        print('-1')
        return
    print(root.data)
    preorder_trav(root.left)
    preorder_trav(root.right)

def inorder_trav(root):
    if not root:
        print('-1')
        return
    inorder_trav(root.left)
    print(root.data)
    inorder_trav(root.right)
    
def postorder_trav(root):
    if not root:
        print('-1')
        return
    postorder_trav(root.left)
    postorder_trav(root.right)
    print(root.data)
    

root = Node(1)
root.left = Node(2)
root.right = Node(3)

root.left.left = Node(4)
root.left.right = Node(5)
root.right.left = Node(6)
root.right.right = Node(7)

root.left.left.left = Node(8)
root.left.left.right = Node(9)
root.left.right.left = Node(10)
root.left.right.right = Node(11)

root.right.left.left = Node(12)
root.right.left.right = Node(13)
root.right.right.left = Node(14)
root.right.right.right = Node(15)




print('----------------------------------')
preorder_trav(root)
print('----------------------------------')
inorder_trav(root)
print('----------------------------------')
postorder_trav(root)
print('----------------------------------')
