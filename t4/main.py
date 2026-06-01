import uuid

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

    left_index = 2 * index + 1
    right_index = 2 * index + 2

    node.left = build_heap_tree(heap, left_index)
    node.right = build_heap_tree(heap, right_index)

    return node


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)

        if node.left:
            graph.add_edge(node.id, node.left.id)

            left_x = x - 1 / 2 ** layer
            pos[node.left.id] = (left_x, y - 1)

            add_edges(graph, node.left, pos, x=left_x, y=y - 1, layer=layer + 1)

        if node.right:
            graph.add_edge(node.id, node.right.id)

            right_x = x + 1 / 2 ** layer
            pos[node.right.id] = (right_x, y - 1)

            add_edges(graph, node.right, pos, x=right_x, y=y - 1, layer=layer + 1)

    return graph


def draw_tree(tree_root):
    if tree_root is None:
        print("Купа порожня.")
        return

    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}

    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}

    plt.figure(
        figsize=(8, 5),
        num="Завдання 4. Візуалізація бінарної купи"
    )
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

    plt.show()


def visualize_heap(heap):
    root = build_heap_tree(heap)
    draw_tree(root)


def main():
    heap = [1, 3, 5, 7, 9, 8, 10, 12, 15]

    visualize_heap(heap)


if __name__ == "__main__":
    main()