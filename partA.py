# imported libraries
# networkx for graph manipulation
import networkx as nx
# random for random number generation
import random

# function to create an undirected graph
def create_undirected_graph():
    # Create a graph
    G = nx.Graph()
    
    # Generate random number of nodes (minimum 20)
    num_nodes = random.randint(20, 24)  
    
    # Add nodes with random positions
    nodes = []
    for i in range(num_nodes):
        node_name = f"n{i+1}"
        # Generate random coordinates within the range of 0 to 20
        x = random.uniform(0, 20)
        y = random.uniform(0, 20)
        nodes.append((node_name, x, y))
        G.add_node(node_name, pos=(x, y))
    
    # Create a cycle to ensure connectivity (num_nodes edges)
    for i in range(num_nodes):
        G.add_edge(f"n{i+1}", f"n{(i+1) % num_nodes + 1}")
    
    # Add between 25 and 30 edges total
    target_edges = random.randint(25, 30)
    
    # Add edges until the number of edges is equal to the target
    while G.number_of_edges() < target_edges:
        # randomly choose two nodes
        node1 = random.choice(nodes)[0]
        node2 = random.choice(nodes)[0]
        # add edge if the randomly chosen nodes are not the same and the edge does not already exist
        if node1 != node2 and not G.has_edge(node1, node2):
            G.add_edge(node1, node2)
    
    return G, nodes

# function to save the graph to a file
def save_to_file(G, nodes, filename="samplenetwork.txt"):
    # Open the file in write mode, overwriting the file if it already exists
    with open(filename, 'w') as f:
        # Write nodes with coordinates
        for node_name, x, y in nodes:
            f.write(f"{node_name} [{x:.2f},{y:.2f}]\n")
        
        f.write("\n")
        
        # Write edges
        for edge in G.edges():
            f.write(f"edge({edge[0]},{edge[1]})\n")


# Create the graph
G, nodes = create_undirected_graph()
    
# Save to file
save_to_file(G, nodes)
