class Node: 
    def __init__(self,k):
        self.key = k
        self.right = None
        self.left = None
        self.p = None
        self.accum = 1
        self.rightSnakes = 0
        self.leftSnakes = 0
class BST:
    def __init__(self):
        self.root = None
    def WSTAW(self,key):
        x = Node(key)
        y = self.root 
        if y == None:
            self.root = x
        else:
            while y != None:
                if self.root.key == key:
                    self.root.accum =+ 1
                elif self.root.key < key:
                    if self.root.left == None:
                        self.root.left = x
                        x.p = self.root
                    else:
                        y = y.left
                elif self.root.key > key:
                    if self.root.left == None:
                        self.root.right = x
                        x.p = self.root
                    else:
                        y = y.right
                