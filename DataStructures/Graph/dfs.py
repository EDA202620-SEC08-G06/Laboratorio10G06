"""Busqueda en profundidad sobre un grafo dirigido."""

from DataStructures.Graph import digraph as grafo
from DataStructures.List import array_list as lista
from DataStructures.Map import map_linear_probing as mapa
from DataStructures.Stack import stack as pila


def dfs(my_graph, source):
    """Recorre desde un origen existente; no garantiza un camino minimo."""
    if not grafo.contains_vertex(my_graph, source):
        raise ValueError("El vertice de origen no existe.")
    visitados = mapa.new_map(grafo.order(my_graph), 0.5)
    mapa.put(visitados, source, {"marked": True, "edge_from": None})
    return dfs_vertex(my_graph, source, visitados)


def dfs_vertex(my_graph, vertex, visited_map):
    """Explora recursivamente los vecinos que aun no han sido visitados."""
    adyacentes = grafo.adjacents(my_graph, vertex)
    if not mapa.contains(visited_map, vertex):
        mapa.put(visited_map, vertex, {"marked": True, "edge_from": None})
    for posicion in range(lista.size(adyacentes)):
        vecino = lista.get_element(adyacentes, posicion)
        if not mapa.contains(visited_map, vecino):
            mapa.put(visited_map, vecino, {
                "marked": True, "edge_from": vertex
            })
            dfs_vertex(my_graph, vecino, visited_map)
    return visited_map


def has_path_to(key_v, visited_map):
    """Indica si el destino fue alcanzado desde el origen."""
    informacion = mapa.get(visited_map, key_v)
    return informacion is not None and informacion["marked"]


def path_to(key_v, visited_map):
    """Retorna una pila independiente con el origen en el tope, o None."""
    if not has_path_to(key_v, visited_map):
        return None
    camino = pila.new_stack()
    actual = key_v
    while actual is not None:
        pila.push(camino, actual)
        actual = mapa.get(visited_map, actual)["edge_from"]
    return camino
