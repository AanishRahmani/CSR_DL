class Node:
    def __init__(self,data=0,right=None,left=None):
        self.data=data
        self.right=right
        self.left=left
    def pr(self):
        if not self:
            print('-1')
            return
        
        print(self.data)
        
        if self.left:
            self.left.pr()
        else:
            print('-1')
        if self.right:
            self.right.pr()
        else:
            print('-1')
root= Node(10)
root.left=Node(20)
root.right=Node(50)


root.pr()