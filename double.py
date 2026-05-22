# # two ways arr linkedlist    arr - left



# class Tree:

#     def __init__(self,data):
#         self.data = data
#         self.child = []
#     def __str__(self,level = 0):
#         ret = "  " * level +str(self.data)
#         for ch in self.child:
#             ret += ch.__str__(level+1)
#         return ret
        

#     def addChild(self,object):
#         self.child.append(object)
#         print("node inserted")


    

# rootNode = Tree("Drinks")
# Hot  = Tree("hot")
# cold  = Tree("cold")
# tea  = Tree("Tea")
# cofee  = Tree("cofee")
# nonAlcholic  = Tree("Nonalcholic ")
# Alcholic  = Tree("Alcholic ")

# rootNode.addChild(Hot)
# rootNode.addChild(cold)
# Hot.addChild(tea)
# Hot.addChild(cofee)
# cold.addChild(nonAlcholic)
# cold.addChild(Alcholic)

# print(rootNode)



# two ways arr linkedlist    arr - left



class Tree:

    def __init__(self,data):
        self.data = data
        self.child = []
    def __str__(self, level=0):

      ret = "   " * level + str(self.data) + "\n"

      for ch in self.child:
 
        ret += ch.__str__(level + 1)

      return ret
        

    def addChild(self,object):
        self.child.append(object)
        print("node inserted")


    

rootNode = Tree("n1")

n2 = Tree("n2")
n3 = Tree("n3")

n4 = Tree("n4")
n5 = Tree("n5")

n6 = Tree("n6")

n7 = Tree("n7")
n8 = Tree("n8")


rootNode.addChild(n2)
rootNode.addChild(n3)

n2.addChild(n4)
n2.addChild(n5)

n3.addChild(n6)

n4.addChild(n7)
n4.addChild(n8)

print(rootNode)


