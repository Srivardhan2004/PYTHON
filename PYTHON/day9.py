class binarytree:
    def __init__(self,data):
        self.dta=data
        self.left=None
        self.right=None
root=binarytree(1)
n2=binarytree(2)
n3=binarytree(3)
n4=binarytree(4)
n5=binarytree(5)
n6=binarytree(6)
root.left=n1
n1.left=n2
n1.right=n3
root.right=n4
n4.right=n6
n4.left=n5