# imported libraries
# networkx for graph manipulation
import networkx as nx
# deque for queue operations
from collections import deque

# function to read the graph from a file
def read_graph_from_file(filename="samplenetwork.txt"):
    
    # create a graph
    G = nx.Graph()
    # create a list to store the nodes
    nodes = []
    
    # Open file in read mode, if the file is not found, an error will be raised
    with open(filename, 'r') as f:  
        lines = f.readlines()
    
    # Parse nodes and edges
    for line in lines:
        line = line.strip()
        if not line:  
            continue
        
         # Parse edge
        if line.startswith('edge('):
            edge_part = line[5:-1]  
            node1, node2 = edge_part.split(',')
            G.add_edge(node1, node2)
        # Parse node
        else:
            parts = line.split(' [')
            if len(parts) == 2:
                node_name = parts[0]
                coords = parts[1].rstrip(']').split(',')
                x, y = float(coords[0]), float(coords[1])
                G.add_node(node_name, pos=(x, y))
                nodes.append((node_name, x, y))
    
    return G, nodes

# function to calculate the edge betweenness centrality
def edge_betweenness_centrality_manual(G):
    # create a dictionary to store the betweenness centrality of each edge
    betweenness = {tuple(sorted(edge)): 0.0 for edge in G.edges()}
    
    # iterate over the nodes in the graph
    for source in G:
        # create a dictionary to store the predecessors of each node
        predecessors = {v: [] for v in G}
        # create a dictionary to store the label of each node
        label = {v: 0.0 for v in G}
        # create a dictionary to store the distance of each node
        distance = {}
        # create a list to store the traversal stack
        traversal_stack = []

        # initialize the label and distance of the source node and add it to the queue
        label[source] = 1.0
        distance[source] = 0
        queue = deque([source])

        # BFS is used to build the shortest-path DAG and node label counts
        while queue:
            # get the next vertex from the queue
            vertex = queue.popleft()
            # add the vertex to the traversal stack
            traversal_stack.append(vertex)
            # iterate over the neighbors of the vertex
            for neighbor in G.neighbors(vertex):
                # if the neighbor is not in the distance dictionary, add it
                if neighbor not in distance:
                    # set the distance of the neighbor to the distance of the current vertex plus 1
                    distance[neighbor] = distance[vertex] + 1
                    # add the neighbor to the queue
                    queue.append(neighbor)
                    
                # if the distance of the neighbor is the same as the distance of the current vertex plus 1, 
                # it means that the current vertex is a predecessor of the neighbor
                if distance.get(neighbor) == distance[vertex] + 1:
                    # Calculate label for each node
                    label[neighbor] += label[vertex]
                    # add the current vertex to the predecessors of the neighbor
                    predecessors[neighbor].append(vertex)
                    
        # DAG Labeling edges and calculating betweenness centrality
        # create a dictionary to store the credit of each node
        credit = {v: 0.0 for v in G}
        # iterate over the traversal stack  
        while traversal_stack:
            # get the next vertex from the traversal stack
            w = traversal_stack.pop()
            # iterate over the predecessors of the vertex
            for v in predecessors[w]:
                # calculate the contribution of the edge
                contribution = (label[v] / label[w]) * (1.0 + credit[w])
                edge = tuple(sorted((v, w)))
                # Calculate betweenness centrality for each edge
                betweenness[edge] += contribution
                # Calculate credit for each node
                credit[v] += contribution

    # In undirected graphs each path is counted twice, so we divide by 2
    for edge in betweenness:
        betweenness[edge] /= 2.0

    return betweenness

# function to find the communities using the Girvan-Newman algorithm
def girvan_newman(G):
    # create a list to store the removed edges
    removed_edges = []
    
    # while the graph is connected, continue to remove edges
    while len(list(nx.connected_components(G))) == 1:
        #calculate betweenness centrality of each edge
        betw = edge_betweenness_centrality_manual(G)
        #find edge with highest betweenness centrality
        max_e = max(betw, key=betw.get)
        #removing edge with highest betweenness centrality
        G.remove_edge(*max_e)
        removed_edges.append(max_e)

    return list(nx.connected_components(G)), removed_edges

