#adjaceny list  and adj matrix
#if graph is complete or almost complete we should use adjaccency matrix
# if the number of edges aref few then we should use adj list
# adjacency list implementation

class Graph:
    def __init__(self):
        self.adjacency_list = {}

    def Addvertex(self, vertex):

        if vertex not in self.adjacency_list.keys():
            self.adjacency_list[vertex] = []
            return True

        return False

    def print_graph(self):

        for vertex in self.adjacency_list:
            print(vertex, ":", self.adjacency_list[vertex])

    def Addedge(self,vertex1 ,vertex2):
        if vertex1 in self.adjacency_list.keys() and vertex2 in self.adjacency_list.keys():
            self.adjacency_list[vertex1].append(vertex2)
            return True
        return False                                                                      
    
    def Removevertex(self, vertex):

        if vertex in self.adjacency_list.keys():

            for othervertex in self.adjacency_list[vertex]:
                self.adjacency_list[othervertex].remove(vertex)

            del self.adjacency_list[vertex]

            return True

        return False
mygraph = Graph()

mygraph.Addvertex("A")
mygraph.Addvertex("B")
mygraph.Addvertex("C")
mygraph.Addvertex("D")
mygraph.Addvertex("E")
mygraph.Addedge("A" ,"B")
mygraph.Addedge("A" ,"C")
mygraph.Addedge("A" ,"D")
mygraph.Addedge("B" ,"E")
mygraph.Addedge("B" ,"A")
mygraph.Addedge("C" ,"D")
mygraph.Addedge("C" ,"A")
mygraph.Addedge("D" ,"E")
mygraph.Addedge("E" ,"B")
mygraph.Addedge("E" ,"D")
mygraph.print_graph()