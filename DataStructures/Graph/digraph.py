
from DataStructures.Map import map_linear_probing as mp
from DataStructures.Graph import vertex as vtx
from DataStructures.List import array_list as lt



def new_graph(order):
    """
    Crea un nuevo grafo dirigido.
    """
    graph = {
        "vertices": mp.new_map(order, 0.5),
        "num_edges": 0
    }
    return graph


def insert_vertex(graph, key, value):
    """
    Inserta un vertice en el grafo.
    """
    anterior = mp.get(graph["vertices"], key)
    if anterior is not None:
        graph["num_edges"] -= vtx.degree(anterior)
    vertice = vtx.new_vertex(key, value)
    mp.put(graph["vertices"], key, vertice)

    return graph


def order(graph):
    """
    Retorna el numero de vertices del grafo.
    """
    return mp.size(graph["vertices"])


def size(graph):
    """
    Retorna el numero de arcos del grafo.
    """
    return graph["num_edges"]


def vertices(graph):
    """
    Retorna una lista con todos los vertices del grafo.
    """
    vertices_list = lt.new_list()

    keys = mp.key_set(graph["vertices"])

    for i in range(lt.size(keys)):
        key = lt.get_element(keys, i)
        lt.add_last(vertices_list, key)

    return vertices_list


def degree(graph, key):
    """
    Retorna el grado de salida de un vertice.
    """
    if not mp.contains(graph["vertices"], key):
        raise Exception("El vertice no existe")

    vertex = mp.get(graph["vertices"], key)

    return vtx.degree(vertex)


def add_edge(graph, vertex_a, vertex_b, weight=1.0):
    """
    Agrega un arco dirigido entre dos vertices.
    """
    if not mp.contains(graph["vertices"], vertex_a):
        raise Exception("El vertice de origen no existe")

    if not mp.contains(graph["vertices"], vertex_b):
        raise Exception("El vertice de destino no existe")

    vertex = mp.get(graph["vertices"], vertex_a)

    if vtx.get_edge(vertex, vertex_b) is None:
        graph["num_edges"] += 1
    vtx.add_adjacent(vertex, vertex_b, weight)

    return graph


def adjacents(graph, key):
    """
    Retorna los vertices adyacentes a un vertice.
    """
    if not mp.contains(graph["vertices"], key):
        raise Exception("El vertice no existe")

    vertex = mp.get(graph["vertices"], key)
    adjacent_map = vtx.get_adjacents(vertex)

    return mp.key_set(adjacent_map)

def edges_vertex(graph, key):
    """
    Retorna los arcos que salen de un vertice.
    """
    if not mp.contains(graph["vertices"], key):
        raise Exception("El vertice no existe")

    vertex = mp.get(graph["vertices"], key)
    adjacent_map = vtx.get_adjacents(vertex)

    return mp.value_set(adjacent_map)

def get_vertex(graph, key):
    """
    Retorna el vertice asociado a una llave.
    """
    if not mp.contains(graph["vertices"], key):
        return None

    return mp.get(graph["vertices"], key)

def update_vertex_info(graph, key, new_value):
    """
    Actualiza la informacion de un vertice.
    """
    if not mp.contains(graph["vertices"], key):
        return graph

    vertex = mp.get(graph["vertices"], key)
    vtx.set_value(vertex, new_value)

    return graph

def get_vertex_information(graph, key):
    """
    Retorna la informacion asociada a un vertice.
    """
    if not mp.contains(graph["vertices"], key):
        raise Exception("El vertice no existe")

    vertex = mp.get(graph["vertices"], key)

    return vtx.get_value(vertex)

def contains_vertex(graph, key):
    """
    Verifica si un vertice existe en el grafo.
    """
    return mp.contains(graph["vertices"], key)
