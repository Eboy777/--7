class Graph1:
    def __init__(self):
        self.nodes = {}

    def add_node(self, value, weight=1):
        if value not in self.nodes:
            self.nodes[value] = {'name': value,  'edges': []}

    def add_edge(self, from_node, to_node):
        if from_node in self.nodes and to_node in self.nodes:
            self.nodes[from_node]['edges'].append(to_node)

    def print_graph(self):
        for node in self.nodes:
            print(self.nodes[node]['name'], self.nodes[node]['edges'])


class Graph2:
    def __init__(self):
        self.nodes = {}

    def add_node(self, node):
        if node not in self.nodes:
            n = node.name
            self.nodes[n] = {'node': node.name, 'path': node.path}

    def print_path(self):
        for n in self.nodes:
            print(self.nodes[n]['node'], self.nodes[n]['path'])


class Node:
    def __init__(self, name, path):
        self.name = name
        self.path = path


def graph1_to_graph2(graph):
    mat = Graph2()
    for node in graph.nodes:
        path = ''
        p = dfs_find_name(graph, 'Продукты', graph.nodes[node]['name'])
        for el in p:
            path = path + el + '/'
        n = Node(graph.nodes[node]['name'], path[:-1])
        mat.add_node(n)
    return mat


def graph2_to_graph1(mat):
    graph = Graph1()
    nodes = set(mat.nodes)
    for key in nodes:
        node_name = mat.nodes[key]['node']
        graph.add_node(node_name)
        links = []
    for key in mat.nodes:
        path = mat.nodes[key]['path']
        parts = path.split('/')
        for i in range(len(parts) - 1):
            parent = parts[i]
            child = parts[i + 1]
            links.append(parent + "," + child)
    edges = set(links)
    for i in edges:
        temp = i.split(',')
        graph.add_edge(temp[0], temp[1])
    return graph


def dfs_find_name(graph, st, name):
    stack = [(st, [st])]
    visited = set()
    while stack:
        node, path = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        if graph.nodes[node]['name'] == name:
            return path
        for neighbor in reversed(graph.nodes[node]['edges']):
            if neighbor not in visited:
                stack.append((neighbor, path + [neighbor]))
    return None

graph1 = Graph1()
graph1.add_node('Продукты', 0)
graph1.add_node('Выпечка', 1)
graph1.add_node('Напитки', 2)
graph1.add_node('Фрукты', 3)
graph1.add_node('Овощи', 4)
graph1.add_node('Булочки', 5)
graph1.add_node('Хлеб', 6)
graph1.add_node('Пироги', 7)
graph1.add_node('Газировки', 8)
graph1.add_node('Соки', 9)
graph1.add_node('Вода', 10)
graph1.add_node('Арбуз', 11)
graph1.add_node('Бананы', 12)
graph1.add_node('Дыня', 13)
graph1.add_node('Помидоры', 14)
graph1.add_node('Огурцы', 15)
graph1.add_node('Картофель', 16)
graph1.add_node('С мясом', 17)
graph1.add_node('С ягодами', 18)

graph1.add_edge("Продукты", "Выпечка")
graph1.add_edge("Продукты", "Напитки")
graph1.add_edge("Продукты", "Фрукты")
graph1.add_edge("Продукты", "Овощи")
graph1.add_edge("Выпечка", "Булочки")
graph1.add_edge("Выпечка", "Хлеб")
graph1.add_edge("Выпечка", "Пироги")
graph1.add_edge("Напитки", "Газировки")
graph1.add_edge("Напитки", "Соки")
graph1.add_edge("Напитки", "Вода")
graph1.add_edge("Фрукты", "Арбуз")
graph1.add_edge("Фрукты", "Бананы")
graph1.add_edge("Фрукты", "Дыня")
graph1.add_edge("Овощи", "Помидоры")
graph1.add_edge("Овощи", "Огурцы")
graph1.add_edge("Овощи", "Картофель")
graph1.add_edge("Пироги", "С мясом")
graph1.add_edge("Пироги", "С ягодами")

node1 = Node('Продукты', 'Продукты')
node2 = Node('Напитки', 'Продукты/Напитки')
node3 = Node('Выпечка', 'Продукты/Выпечка')
node4 = Node('Фрукты', 'Продукты/Фрукты')
node5 = Node('Овощи', 'Продукты/Овощи')
node6 = Node('Соки', 'Продукты/Напитки/Соки')
node7 = Node('Вода', 'Продукты/Напитки/Вода')
node8 = Node('Газировки', 'Продукты/Напитки/Газировки')
node9 = Node('Булочки', 'Продукты/Выпечка/Булочки')
node10 = Node('Хлеб', 'Продукты/Выпечка/Хлеб')
node11 = Node('Пироги', 'Продукты/Выпечка/Пироги')
node12 = Node('Арбузы', 'Продукты/Фрукты/Арбузы')
node13 = Node('Бананы', 'Продукты/Фрукты/Бананы')
node14 = Node('Дыни', 'Продукты/Фрукты/Дыни')
node15 = Node('Помидоры', 'Продукты/Овощи/Помидоры')
node16 = Node('Огурцы', 'Продукты/Овощи/Огурцы')
node17 = Node('Картофель', 'Продукты/Овощи/Картофель')
node18 = Node('С мясом', 'Продукты/Выпечка/Пироги/С мясом')
node19 = Node('С ягодами', 'Продукты/Выпечка/Пироги/С ягодами')

graph2 = Graph2()
graph2.add_node(node1)
graph2.add_node(node2)
graph2.add_node(node3)
graph2.add_node(node4)
graph2.add_node(node5)
graph2.add_node(node6)
graph2.add_node(node7)
graph2.add_node(node8)
graph2.add_node(node9)
graph2.add_node(node10)
graph2.add_node(node11)
graph2.add_node(node12)
graph2.add_node(node13)
graph2.add_node(node14)
graph2.add_node(node15)
graph2.add_node(node16)
graph2.add_node(node17)
graph2.add_node(node18)
graph2.add_node(node19)

print('Список смежностей:')
graph1.print_graph()
print('_' * 60)
print('Из списка смежностей в материализованный путь')
graph1_to_graph2(graph1).print_path()
print('_' * 60)
print('Материализованный путь:')
graph2.print_path()
print('_' * 60)
print('Из материализованного пути в список смежностей')
graph2_to_graph1(graph2).print_graph()
