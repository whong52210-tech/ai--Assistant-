import networkx as nx
import matplotlib.pyplot as plt


def generate_graph(text):
    # 简单示例：假设每个句子开头的名词作为节点
    sentences = text.split('.')
    nodes = [s.split()[0] for s in sentences if s]

    G = nx.Graph()
    for i in range(len(nodes) - 1):
        G.add_edge(nodes[i], nodes[i + 1])

    nx.draw(G, with_labels=True)
    plt.savefig("output_graph.png")