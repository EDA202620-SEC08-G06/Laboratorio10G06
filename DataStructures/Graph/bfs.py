"""Busqueda en anchura para minimizar el numero de arcos."""

from DataStructures.Graph import digraph as grafo
from DataStructures.List import array_list as lista
from DataStructures.Map import map_linear_probing as mapa
from DataStructures.Queue import queue as cola
from DataStructures.Stack import stack as pila


def bfs(my_graph, source):
    """Crea el mapa de recorrido desde un origen existente."""
    if not grafo.contains_vertex(my_graph, source):
        raise ValueError("El vertice de origen no existe.")
    visitados = mapa.new_map(grafo.order(my_graph), 0.5)
    return bfs_vertex(my_graph, source, visitados)


def bfs_vertex(my_graph, source, visited_map):
    """Marca al descubrir y recorre por niveles usando la cola del curso."""
    if not grafo.contains_vertex(my_graph, source):
        raise ValueError("El vertice de origen no existe.")
    pendientes = cola.new_queue()
    mapa.put(visited_map, source, {
        "marked": True, "edge_from": None, "dist_to": 0
    })
    cola.enqueue(pendientes, source)
    while not cola.is_empty(pendientes):
        actual = cola.dequeue(pendientes)
        distancia = mapa.get(visited_map, actual)["dist_to"]
        adyacentes = grafo.adjacents(my_graph, actual)
        for posicion in range(lista.size(adyacentes)):
            vecino = lista.get_element(adyacentes, posicion)
            if not mapa.contains(visited_map, vecino):
                mapa.put(visited_map, vecino, {
                    "marked": True,
                    "edge_from": actual,
                    "dist_to": distancia + 1
                })
                cola.enqueue(pendientes, vecino)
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
