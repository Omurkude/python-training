# each mode has either 2 or 0 node no node has a single child all levels except possibly  that last are completely filled node in the last level ar efillef from left to right
# all internal nodes have exactly same two nodes  all leafes nodes at the same level

class BSTNode:

    def __init__(self, data):

        self.data = data
        self.leftchild = None
        self.rightchild = None


def insertnode(rootnode, nodevalue):

    if rootnode.data is None:

        rootnode.data = nodevalue

    elif nodevalue <= rootnode.data:

        if rootnode.leftchild is None:

            rootnode.leftchild = BSTNode(nodevalue)

        else:

            insertnode(rootnode.leftchild, nodevalue)

    else:

        if rootnode.rightchild is None:

            rootnode.rightchild = BSTNode(nodevalue)

        else:

            insertnode(rootnode.rightchild, nodevalue)


def preorder(rootnode):

    if rootnode is None:

        return

    print(rootnode.data)

    preorder(rootnode.leftchild)

    preorder(rootnode.rightchild)

def inorder(rootnode):

    if rootnode is None:

        return
    inorder(rootnode.leftchild)
    print(rootnode.data)
    inorder(rootnode.rightchild)


def postrder(rootnode):

    if rootnode is None:

        return
    postrder(rootnode.leftchild)
    postrder(rootnode.rightchild)
    
    print(rootnode.data)

def searchnode(rootnode, nodevalue):

    if rootnode is None:

        return "Node not found"

    if rootnode.data == nodevalue:

        return "Node found"

    elif nodevalue < rootnode.data:

        return searchnode(rootnode.leftchild, nodevalue)

    else:

        return searchnode(rootnode.rightchild, nodevalue)


newBST = BSTNode(None)

insertnode(newBST, 50)
insertnode(newBST, 90)
insertnode(newBST, 30)
insertnode(newBST, 60)
insertnode(newBST, 80)
insertnode(newBST, 100)
insertnode(newBST, 20)
insertnode(newBST, 40)

preorder(newBST)
print("inorder")
inorder(newBST)
print("postorder")
postrder(newBST)

print(searchnode(newBST, 80))






##
