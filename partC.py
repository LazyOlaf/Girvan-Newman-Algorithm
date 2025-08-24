# imported libraries
# Import functions from partB
from partB import read_graph_from_file, girvan_newman
# import copy for deepcopy
import copy
# networkx for graph manipulation
import networkx as nx
# matplotlib for visualization
import matplotlib.pyplot as plt

# function to visualize both graphs 
def visualize_graph(G, communities=None, removed_edges=None):
    
    # visualize both graphs side by side
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14 , 7))
    
    # Get node positions
    pos = nx.get_node_attributes(G, 'pos')
    
    # Visualize original graph on the left
    ax1.set_title("Original Graph", fontsize=14)
    
    # draw the original graph
    nx.draw(
        G, 
        pos, 
        ax=ax1, 
        with_labels=True,
        node_color='blue',
        node_size=400,
        font_size=9,
        font_weight='bold',
        edge_color='gray',
        width=1.5,
    )
    
    # Visualize communities with removed edges on the right
    if communities is not None:
        
        # storing the base colors to be used for the communities
        base_colors = [
            'blue', 'red',
        ]

        # Build a node->community index map for O(1) lookup
        # Store the nodes in each community
        node_to_comm = {}
        
        # Assign each node to a community
        for idx, community in enumerate(communities):
            for n in community:
                node_to_comm[n] = idx
                
        # node_to_comm = {
        #    'n1': 0, 'n4': 0, 'n7': 0, ..., # All in Community 0
        #    'n2': 1, 'n3': 1, 'n5': 1, ...   # All in Community 1
        #}
        
        
        # Assign community colors to the nodes
        node_colors = []
        for node in G.nodes():
            comm_idx = node_to_comm.get(node, 0)
            node_colors.append(base_colors[comm_idx % 2])

        # Draw the graph with the communities
        nx.draw(
            G,
            pos,
            ax=ax2,
            with_labels=True,
            node_color=node_colors,
            node_size=400,
            font_size=9,
            font_weight='bold',
            edge_color='gray',
            width=1.5,
        )

        # Draw removed edges 
        if removed_edges:
            for edge in removed_edges:
                x_coords = [pos[edge[0]][0], pos[edge[1]][0]]
                y_coords = [pos[edge[0]][1], pos[edge[1]][1]]
                ax2.plot(x_coords, y_coords, '--', color='green', linewidth=3, alpha=0.7)

        # Create legend entries 
        legend_elements = []
        
        # legend entries for each community
        for i, community in enumerate(communities):
            legend_elements.append(
                plt.Line2D(
                    [0],
                    [0],
                    marker='o',
                    color='w',
                    markerfacecolor=base_colors[i % 2],
                    markersize=8,
                    label=f'Community {i+1}: {len(community)} nodes',
                )
            )
        
        # legend entry for removed edges
        if removed_edges:
            legend_elements.append(
                plt.Line2D(
                    [0], 
                    [0], 
                    color='green', 
                    linestyle='--', 
                    linewidth=2.5,
                    label=f'Removed Edges ({len(removed_edges)} total)'
                )
            )
            
        # Add legend to the graph
        if legend_elements:
            ax2.legend(
                handles=legend_elements, 
                loc='upper right', 
                fontsize=10, 
                bbox_to_anchor=(1.0, 1.0)
                )
        ax2.set_title("Graph After Community Detection", fontsize=14)
    else:
        # If no communities, show the same graph on both sides
        ax2.set_title("Graph After Community Detection", fontsize=14)
        nx.draw(
            G, pos, ax=ax2, with_labels=True,
            node_color='blue',
            node_size=400,
            font_size=9,
            font_weight='bold',
            edge_color='gray',
            width=1.5,
        )
    
    # Adjust layout to prevent overlap and ensure everything fits
    plt.subplots_adjust(left=0.05, right=0.95, top=0.9, bottom=0.05, wspace=0.3)
    
    # Show the plot and keep it open
    plt.show()

# try to read the graph from the file
try:
    G, nodes = read_graph_from_file()
    
    # Create a copy of the original graph for comparison
    G_original = copy.deepcopy(G)
    
    # Detect communities using Girvan-Newman algorithm from partB
    communities, removed_edges = girvan_newman(G)
    
    # Visualize both graphs side by side
    visualize_graph(G_original, communities=communities, removed_edges=removed_edges)
    
    
# If the .txt file is not found, print an error message
except FileNotFoundError:
    print("Error: samplenetwork.txt not found. Run partA.py first to create it.")
    
# If any other error occurs, print the error message
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()