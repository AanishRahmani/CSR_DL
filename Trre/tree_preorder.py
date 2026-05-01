from collections import deque


class Node:
    def __init__(self,data,left=None, right=None):
        self.data=data
        self.left=left
        self.right=right
    
class BuildTree:
    def __init__(self):
        self.ind=-1
    def buildTree(self,nodes):  # building tree using preoder 
        
        self.ind+=1
        if self.ind >= len(nodes) or nodes[self.ind] == -1  : return None
        NewNode = Node(nodes[self.ind])
        NewNode.left=self.buildTree(nodes)
        NewNode.right=self.buildTree(nodes)
        
        return NewNode

def PreOrder(root):
    if not root : return 
    print(root.data)
    PreOrder(root.left)
    PreOrder(root.right)

def InOrder(root):
    if not root: return
    InOrder(root.left)
    print(root.data)
    InOrder(root.right)

def postOrder(root):
    if not root: return 
    postOrder(root.left)
    postOrder(root.right)
    print(root.data)


def LevelOrder(root):
    if not root: return
    q=deque()
    q.append(root)
    q.append(None)
    while q:
        curr=q.popleft()
        if not curr:
            print()
            if not q: break
            else: q.append(None)
        else:
            print(curr.data," ")
            if curr.left: q.append(curr.left)
            if curr.right: q.append(curr.right)


def CountNodes(root):
    if not root: return 0
    leftCount=CountNodes(root.left)
    rightCount=CountNodes(root.right)
    return leftCount+rightCount+1 

def SumOfTree(root,sum=0):
    if not root : return 0
    sum+=root.data
    if not root.left and not root.right: return sum
    leftSum=SumOfTree(root.left,sum)
    rightSum=SumOfTree(root.right,sum)
    return leftSum+rightSum


def Height(root):
    if not root : return 0
    leftHeight=Height(root.left)
    rightHeight=Height(root.right)
    maxHeight=max(leftHeight,rightHeight)+1
    return maxHeight


#################################
class TreeInfo:
    def __init__(self,diameter,height):
        self.diameter=diameter
        self.height=height

def Diameter(root):

    if not root: return TreeInfo(0,0)
    left = Diameter(root.left)
    right = Diameter(root.right)

    height=max(left.height,right.height)+1

    diamL=left.diameter
    diamR=right.diameter
    diamRoot=left.height+right.height+1
    max_diam=max(diamL,diamR,diamRoot)
    myTreeInfo=TreeInfo(max_diam,height)
    return myTreeInfo
#################################

nodes=[1,2,3,4,5,-1,16,-1,-1,-1,7,8,9,-1,0,5,-1]
MyTree=BuildTree()
root = MyTree.buildTree(nodes)
print("Tree built successfully with root value:", root.data if root else "None")
print("--------------------------------------------------------")
PreOrder(root)
print("--------------------------------------------------------")
InOrder(root)
print("--------------------------------------------------------")
postOrder(root)
print("--------------------------------------------------------")
LevelOrder(root)
print("--------------------------------------------------------")
print(CountNodes(root))
print("--------------------------------------------------------")
print(SumOfTree(root))
print("--------------------------------------------------------")
print(Height(root))
print("--------------------------------------------------------")

res=Diameter(root)
print(res.diameter)
print(res.height)
print("--------------------------------------------------------")
