# Part A

In this part we create an undirected graph with at least 20 nodes and 25+ edges, following the specified format.

## Features

- **Graph Generation**: Creates an undirected graph with 20-24 nodes (randomly generated, minimum 20)
- **Edge Creation**: Generates 25-30 edges (randomly generated, minimum 25)
- **File Output**: Saves the graph to `samplenetwork.txt` in the required format
- **Connectivity**: Ensures the graph is connected through a cycle structure
- **Coordinates**: Random positions in 20x20 coordinate space

## File Format

The `samplenetwork.txt` file follows this structure:
```
n1 [x1,y1]
n2 [x2,y2]
n3 [x3,y3]
...
nn [xn,yn]

edge(n1,n3)
edge(n3,n2)
...
```

Where:
- Each node has a name (n1, n2, etc.) and coordinates [x,y]
- Each edge is defined as `edge(node1,node2)`
- Node names and visible labels are identical as specified

# Part B

This part implements the Girvan-Newman community detection algorithm.

## Features

- **Edge Betweenness Centrality**: Implementation of edge betweenness calculation
- **Community Detection**: Iteratively removes edges with highest betweenness until communities form
- **Algorithm**: Continues until the graph splits into 2 connected components
- **Edge Tracking**: Records all removed edges

## Algorithm Steps

1. **Calculate edge betweenness centrality** for all edges
2. **Identify edge with highest betweenness** centrality
3. **Remove that edge** from the graph
4. **Check if communities formed** (graph split into components)
5. **Repeat** until communities are detected

## Functions

- `edge_betweenness_centrality_manual(G)`: Computes betweenness centrality for all edges
- `girvan_newman(G)`: Main algorithm that detects communities and returns:
  - List of communities (connected components)
  - List of removed edges

# Part C

This part creates side-by-side visualizations of the original and community-detected graphs.

## Features

- **Side-by-Side visualization**: Original graph (left) and Community-detected graph (right) visualized side-by-side for better understanding
- **Community Coloring**: Nodes colored by community membership (blue/red)
- **Removed Edges**: Green dashed lines show edges removed during algorithm
- **Interactive Legend**: Shows community sizes and removed edge count

## Visualization Elements

- **Left Subplot**: Original graph with all edges intact
- **Right Subplot**: Community-detected graph with:
  - Nodes colored by community (blue/red)
  - Remaining edges in gray
  - Removed edges as green dashed lines
  - Legend showing community information

# Installation

1. Install the required packages:
```bash
pip install -r requirements.txt
```

# Usage

## Step 1: Generate the Network (Optional as one has been generated already)
```bash
python partA.py
```
This creates `samplenetwork.txt` with your graph.

## Step 2: Visualize Results
```bash
python partC.py
```
This shows the side-by-side comparison of original vs. community-detected graphs.


# Dependencies

- `networkx>=2.8.0`: Graph creation, manipulation, and algorithms
- `matplotlib>=3.5.0`: Graph visualization and plotting
- `numpy>=1.21.0`: Numerical operations and array handling

# Output Files

- `partA.py`: Graph generation script
- `partB.py`: Girvan-Newman algorithm implementation
- `partC.py`: Visualization script
- `samplenetwork.txt`: Graph definition file
- `requirements.txt`: Python package dependencies
- `README.md`: This comprehensive documentation

# Final Results

The visual output of the Girvan-Newman algorithm shows:
- Connected components divided in **2 communities** 
- **Clear separation** between network components using 2 different colors
- **Identified bridge edges** that were removed to create communities

