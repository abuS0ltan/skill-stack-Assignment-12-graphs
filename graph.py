from vertex import Vertex

class Graph:
    def __init__(self):
        self.vertices = []

   
    def add_location(self, label):
       
        if not any(v.label == label for v in self.vertices):
            self.vertices.append(Vertex(label))

    def remove_location(self, label):
        vertex = self.find_vertex(label)
        if vertex:
            
            self.vertices = [v for v in self.vertices if v.label != label]
           
            for v in self.vertices:
                v.remove_edge(vertex)

    def find_vertex(self, label):
        for v in self.vertices:
            if v.label == label:
                return v
        return None

   
    def add_road(self, src_label, dest_label, weight):
        src_v = self.find_vertex(src_label)
        dest_v = self.find_vertex(dest_label)
        if src_v and dest_v:
            src_v.add_edge(dest_v, weight)

    def remove_road(self, src_label, dest_label):
        src_v = self.find_vertex(src_label)
        dest_v = self.find_vertex(dest_label)
        if src_v and dest_v:
            src_v.remove_edge(dest_v)

   
    def __str__(self):
        st = ""
        for v in self.vertices:
            st += str(v) + "\n"
        return st

    def bfs_reachable(self, start_label):
        start_vertex = self.find_vertex(start_label)
        if not start_vertex:
            return [] 
        visited = set()
        queue = [start_vertex]
        reachable = []
        while queue:
            vertex = queue.pop(0)
            if vertex.label not in visited:
                visited.add(vertex.label)
                reachable.append(vertex.label)
                for edge in vertex.edges:
                    if edge.target.label not in visited:
                        queue.append(edge.target)
        return reachable

    def shortest_path(self, start_label, dest_label):
        # prepare
        start_vertex = self.find_vertex(start_label)
        dest_vertex = self.find_vertex(dest_label)
        if not start_vertex or not dest_vertex:
            return (float('inf'), []) 

        
        distances = {}
        previous = {}
        for v in self.vertices:
            distances[v.label] = float('inf')
            previous[v.label] = None
        distances[start_label] = 0

        visited = set()

        while True:
            
            current_vertex = None
            for v in self.vertices:
                if v.label not in visited:
                    if current_vertex is None or distances[v.label] < distances[current_vertex.label]:
                        current_vertex = v

            if current_vertex is None:
                break  
            if distances[current_vertex.label] == float('inf'):
                break 
            visited.add(current_vertex.label)

          
            if current_vertex.label == dest_label:
                break

            
            for edge in current_vertex.edges:
                new_dist = distances[current_vertex.label] + edge.weight
                if new_dist < distances[edge.target.label]:
                    distances[edge.target.label] = new_dist
                    previous[edge.target.label] = current_vertex.label

       
        if distances[dest_label] == float('inf'):
            return (float('inf'), [])  

        path = []
        curr = dest_label
        while curr is not None:
            path.append(curr)
            curr = previous[curr]
        path.reverse()

        return (distances[dest_label], path)
