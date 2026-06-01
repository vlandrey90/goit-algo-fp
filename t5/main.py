import uuid
from collections import deque

import matplotlib.pyplot as plt
import networkx as nx


class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def build_heap_tree(heap, index=0):
    if index >= len(heap):
        return None

    node = Node(heap[index])
    node.left = build_heap_tree(heap, 2 * index + 1)
    node.right = build_heap_tree(heap, 2 * index + 2)

    return node


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)

        if node.left:
            graph.add_edge(node.id, node.left.id)
            left_x = x - 1 / 2**layer
            pos[node.left.id] = (left_x, y - 1)
            add_edges(graph, node.left, pos, left_x, y - 1, layer + 1)

        if node.right:
            graph.add_edge(node.id, node.right.id)
            right_x = x + 1 / 2**layer
            pos[node.right.id] = (right_x, y - 1)
            add_edges(graph, node.right, pos, right_x, y - 1, layer + 1)

    return graph


def generate_color(step, total_steps):
    start_color = 40
    end_color = 240

    value = int(
        start_color + (end_color - start_color) * step / max(total_steps - 1, 1)
    )

    return f"#{value:02x}{value:02x}ff"


def reset_colors(root):
    stack = [root]

    while stack:
        node = stack.pop()

        if node:
            node.color = "skyblue"
            stack.append(node.right)
            stack.append(node.left)


def dfs_traversal(root):
    if root is None:
        return []

    result = []
    stack = [root]

    while stack:
        node = stack.pop()
        result.append(node)

        if node.right:
            stack.append(node.right)

        if node.left:
            stack.append(node.left)

    return result


def bfs_traversal(root):
    if root is None:
        return []

    result = []
    queue = deque([root])

    while queue:
        node = queue.popleft()
        result.append(node)

        if node.left:
            queue.append(node.left)

        if node.right:
            queue.append(node.right)

    return result


def draw_tree(tree_root, title, traversal_order=None):
    if tree_root is None:
        print("Дерево порожнє.")
        return

    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}

    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}

    plt.figure(figsize=(10, 6), num=title)

    nx.draw(
        tree,
        pos=pos,
        labels=labels,
        arrows=False,
        node_size=2500,
        node_color=colors,
        font_size=12,
        font_weight="bold",
    )

    plt.title(title, fontsize=14, fontweight="bold")

    if traversal_order:
        plt.figtext(
            0.5,
            0.02,
            f"Порядок обходу: {traversal_order}",
            ha="center",
            fontsize=11,
        )

    plt.show()


def visualize_traversal(root, traversal_function, title):
    reset_colors(root)

    visited_nodes = traversal_function(root)
    total_steps = len(visited_nodes)

    for index, node in enumerate(visited_nodes):
        node.color = generate_color(index, total_steps)

    traversal_order = " -> ".join(str(node.val) for node in visited_nodes)

    print(title)
    print("Порядок обходу:", traversal_order)

    draw_tree(root, title, traversal_order)


def main():
    heap = [1, 3, 5, 7, 9, 8, 10, 12, 15]
    root = build_heap_tree(heap)

    visualize_traversal(root, dfs_traversal, "DFS: обхід дерева в глибину")
    visualize_traversal(root, bfs_traversal, "BFS: обхід дерева в ширину")


if __name__ == "__main__":
    main()