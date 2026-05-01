from collections import deque

class Node:
    def __init__(self,data=0,left=None,right=None):
        self.data=data
        self.left=left
        self.right=right

def pre_ord(root):
    if not root : return
    print(root.data)
    pre_ord(root.left)
    pre_ord(root.right)

def in_ord(root):
    if not root: return
    in_ord(root.left)
    print(root.data)
    in_ord(root.right)

def post_ord(root):
    if not root : return
    post_ord(root.left)
    post_ord(root.right)
    print(root.data)

def lv_ord(root):
    if not root : return
    q=deque()
    q.append(root)
    while q:
        node=q.popleft()
        print(node.data)
        if node.left:q.append(node.left)
        if node.right:q.append(node.right)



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


print('-----------------------------------')
print('preorder traversal')
pre_ord(root)
print('-----------------------------------')
print('inorder traversal')
in_ord(root)
print('-----------------------------------')
print('postorder traversal')
post_ord(root)
print('-----------------------------------')
print('levelorder traversal')
lv_ord(root)
print('-----------------------------------')
