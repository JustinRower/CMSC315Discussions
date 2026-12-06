"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    Queues are used because the oldest discovered node is processed first,
    which keeps the traversal level by level.
    Neighbors are added to the queue to explore them in the next level.
    DFS uses a stack (or recursion), so it goes as deep as it can down one path
    before backtracking.
    """
    
    # Handle a missing start node safely
    if start not in graph:
        return []
    
    # Track visited nodes to prevent revisiting nodes
    visited = {start: True}
    queue = deque([start])
    order = []
    
    while queue:
        # Take from the front (FIFO)
        node = queue.popleft()
        order.append(node)
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited[neighbor] = True
                queue.append(neighbor)
    
    return order


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.
    
    # Nodes represent people in a social network.
    # Edges represent friendships (undirected, so both people list each other).
    graph = {
        "Alice": ["Bob", "Carol"],
        "Bob":   ["Alice", "Dave", "Eve"],
        "Carol": ["Alice", "Frank"],
        "Dave":  ["Bob"],
        "Eve":   ["Bob", "Frank"],
        "Frank": ["Carol", "Eve"]
    }
    print("\n=== GRAPH STRUCTURE ===")
    for person, friends in graph.items():
        print(f"{person}: {', '.join(friends)}")

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    """
    BFS visits nodes level by level because the queue is first in, first out. A node's 
    neighbors go to the back of the queue, behind everything already waiting. So nodes 
    closer to the start are always processed before nodes farther away.
    """
    print("\n=== BFS TRAVERSAL ===")
    start_node = "Alice"
    traversal_order = bfs(graph, start_node)
    print(f"\nBFS traversal starting from {start_node}:")
    print("Visit order: " + " -> ".join(traversal_order))
    graph["Ashley"] = ["Bob", "Alice"]
    graph["Alice"].append("Ashley")
    graph["Bob"].append("Ashley")
    print("Added node: \"Ashley\" with friends Bob and Alice.")
    print("\nNew BFS traversal starting from Alice:")
    traversal_order = bfs(graph, start_node)
    print("Visit order: " + " -> ".join(traversal_order))

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    # Edge case 1: Start from a different node.
    # The traversal order changes because "levels" are measured from the
    # start node. Starting at Dave, Bob is level 1, so he is visited first.
    print("\nEdge case 1: Start from a different node (Dave)")
    print("Visit order: " + " -> ".join(bfs(graph, "Dave")))

    # Edge case 2: Disconnected graph.
    # BFS only reaches nodes connected to the start node. Xavier and Yara are
    # friends with each other but not with anyone in the main group, so
    # starting from Alice never visits them.
    disconnected_graph = dict(graph)
    disconnected_graph["Xavier"] = ["Yara"]
    disconnected_graph["Yara"] = ["Xavier"]
    print("\nEdge case 2: Disconnected graph (Xavier and Yara are separate)")
    print("Visit order from Alice: " + " -> ".join(bfs(disconnected_graph, "Alice")))
    print("Xavier and Yara are never visited because no path leads to them.")

    # Edge case 3: Missing start node.
    # bfs checks that the start node exists first and returns an empty list
    # instead of crashing with a KeyError.
    print("\nEdge case 3: Missing start node (Zoe is not in the graph)")
    missing_order = bfs(graph, "Zoe")
    print("Visit order: " + (" -> ".join(missing_order) if missing_order else "(nothing to traverse)"))



if __name__ == "__main__":
    main()