# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explores graph traversal using Breadth-First Search (BFS).

## Learning Objectives

- Represent graphs using adjacency lists
- Implement BFS
- Use queues in graph traversal
- Analyze graph traversal behavior

## Requirements

1. Create a graph.
2. Perform BFS traversal.
3. Add nodes or edges.
4. Demonstrate edge cases.
5. Analyze BFS behavior.
6. Create a real-world graph example.

## Project Functionality

The program is in `unit8_discussion.py`. Run it with `python unit8_discussion.py`.

### `bfs(graph, start)`

- Performs a Breadth-First Search on a graph stored as an adjacency list (a dictionary mapping each node to a list of its neighbors).
- Uses a queue (`collections.deque`) so nodes are processed first in, first out, which visits nodes level by level.
- Tracks visited nodes so no node is queued or visited more than once, including when the graph contains cycles.
- Returns the nodes in the order they were visited.
- Returns an empty list if the start node is not in the graph.

### Graph

- Models a social network. Each node is a person and each edge is a friendship.
- Friendships are undirected, so both people list each other as neighbors.
- Contains six people (Alice, Bob, Carol, Dave, Eve and Frank) with multiple connections between them.
- The adjacency list is printed, one person and their friends per line.

### BFS Traversal

- Runs BFS from a chosen start node (Alice) and prints the visit order.
- Adds a new person (Ashley) as a friend of Alice and Bob, then runs BFS again to show how the traversal changes.
- Comments in the code explain how BFS visits nodes level by level.

### Edge Cases

1. **Different start node:** runs BFS from Dave to show the order depends on where the search starts.
2. **Disconnected graph:** adds two people (Xavier and Yara) who are friends with each other but not with the main group, showing BFS only reaches nodes connected to the start node.
3. **Missing start node:** runs BFS from a person who is not in the graph, which is handled safely without an error.


## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare BFS and DFS conceptually and describe real-world applications and use cases.

