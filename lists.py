class Node: 
    def _init_(self,k):
        self.key = k
        self.next = None
        self.prev = None
class LinkedList:
    def __init__(self):
        self.head = None
    def ListInsert(self,x):
        x.next = self.head
        if self.head != None:
            self.head.prev = x
        self.head = x
        x.prev = None

