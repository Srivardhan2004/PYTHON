class BinarySearchTree:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
    def insert(self,data):
        if self.data:
            if data<self.data:
                if self.left is None:
                    self.left=BinarySearchTree(data)
                else:
                    self.left.insert(data)
            elif data>self.data: 
                if self.right is None:
                    self.right=BinarySearchTree(data)
                else:
                    self.right.insert(data)
        else:
            self.data=data
        
    def search(self,data):
            if data<self.data:
                if self.left is None:
                    return "not found"
                else:
                    return self.left.search(data)
            elif data>self.data:
                if self.right is None:
                    return "not found"
                else:
                    return self.right.search(data)
            else:
                return "found"
bst=BinarySearchTree(5)
bst.insert(3)
bst.insert(7)
bst.insert(1)
bst.insert(4)
bst.insert(6)
bst.insert(8)
bst.insert(2)
bst.insert(9)
bst.insert(10)
bst.insert(11)
print("  ",bst.data,"\n",bst.left.data," ",bst.right.data)
print(bst.left.left.data,bst.left.right.data,end=" ")
print(bst.right.left.data,bst.right.right.data)
print(bst.search(6))
print(bst.search(12))
print(bst.data+bst.data+bst.left.data+bst.right.data+bst.left.left.data+bst.left.right.data+bst.right.left.data+bst.right.right.data)