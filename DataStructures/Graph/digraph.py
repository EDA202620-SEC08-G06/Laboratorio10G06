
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


def insert_vertex(my_graph, key_u, info_u):
    """
    Inserta un vertice en el grafo.
    """
    anterior = mp.get(my_graph["vertices"], key_u)
    if anterior is not None:
        my_graph["num_edges"] -= vtx.degree(anterior)
    vertice = vtx.new_vertex(key_u, info_u)
    mp.put(my_graph["vertices"], key_u, vertice)

    return my_graph


def order(my_graph):
    """
    Retorna el numero de vertices del grafo.
    """
    return mp.size(my_graph["vertices"])


def size(my_graph):
    """
    Retorna el numero de arcos del grafo.
    """
    return my_graph["num_edges"]


def vertices(my_graph):
    """
    Retorna una lista con todos los vertices del grafo.
    """
    vertices_list = lt.new_list()

    keys = mp.key_set(my_graph["vertices"])

    for i in range(lt.size(keys)):
        key = lt.get_element(keys, i)
        lt.add_last(vertices_list, key)

    return vertices_list


def degree(my_graph, key_u):
    """
    Retorna el grado de salida de un vertice.
    """
    if not mp.contains(my_graph["vertices"], key_u):
        raise Exception("El vertice no existe")

    vertex = mp.get(my_graph["vertices"], key_u)

    return vtx.degree(vertex)


def add_edge(my_graph, key_u, key_v, weight=1.0):
    """
    Agrega un arco dirigido entre dos vertices.
    """
    if not mp.contains(my_graph["vertices"], key_u):
        raise Exception("El vertice de origen no existe")

    if not mp.contains(my_graph["vertices"], key_v):
        raise Exception("El vertice de destino no existe")

    vertex = mp.get(my_graph["vertices"], key_u)

    if vtx.get_edge(vertex, key_v) is None:
        my_graph["num_edges"] += 1
    vtx.add_adjacent(vertex, key_v, weight)

    return my_graph


def adjacents(my_graph, key_u):
    """
    Retorna los vertices adyacentes a un vertice.
    """
    if not mp.contains(my_graph["vertices"], key_u):
        raise Exception("El vertice no existe")

    vertex = mp.get(my_graph["vertices"], key_u)
    adjacent_map = vtx.get_adjacents(vertex)

    return mp.key_set(adjacent_map)

def edges_vertex(my_graph, key_u):
    """
    Retorna los arcos que salen de un vertice.
    """
    if not mp.contains(my_graph["vertices"], key_u):
        raise Exception("El vertice no existe")

    vertex = mp.get(my_graph["vertices"], key_u)
    adjacent_map = vtx.get_adjacents(vertex)

    return mp.value_set(adjacent_map)

def get_vertex(my_graph, key_u):
    """
    Retorna el vertice asociado a una llave.
    """
    if not mp.contains(my_graph["vertices"], key_u):
        return None

    return mp.get(my_graph["vertices"], key_u)

def update_vertex_info(my_graph, key_u, new_info_u):
    """
    Actualiza la informacion de un vertice.
    """
    if not mp.contains(my_graph["vertices"], key_u):
        return my_graph

    vertex = mp.get(my_graph["vertices"], key_u)
    vtx.set_value(vertex, new_info_u)

    return my_graph

def get_vertex_information(my_graph, key_u):
    """
    Retorna la informacion asociada a un vertice.
    """
    if not mp.contains(my_graph["vertices"], key_u):
        raise Exception("El vertice no existe")

    vertex = mp.get(my_graph["vertices"], key_u)

    return vtx.get_value(vertex)

def contains_vertex(my_graph, key_u):
    """
    Verifica si un vertice existe en el grafo.
    """
    return mp.contains(my_graph["vertices"], key_u)
