"""Caminos minimos con Dijkstra sobre los TAD del curso."""

from DataStructures.Graph import digraph as grafo
from DataStructures.Graph import dijsktra_structure as estructura_dijkstra
from DataStructures.Graph import edge as arco
from DataStructures.List import array_list as lista
from DataStructures.Map import map_linear_probing as mapa
from DataStructures.Priority_queue import priority_queue as cola_prioridad
from DataStructures.Stack import stack as pila


def dijkstra(my_graph, source):
    """Calcula las distancias desde un origen existente con pesos no negativos."""
    if not grafo.contains_vertex(my_graph, source):
        raise ValueError("El vertice de origen no existe.")

    estructura = estructura_dijkstra.new_dijsktra_structure(
        source, grafo.order(my_graph))
    vertices = grafo.vertices(my_graph)
    for posicion in range(lista.size(vertices)):
        vertice = lista.get_element(vertices, posicion)
        mapa.put(estructura["visited"], vertice, {
            "marked": False,
            "edge_from": None,
            "dist_to": float("inf")
        })

    mapa.get(estructura["visited"], source)["dist_to"] = 0
    cola_prioridad.insert(estructura["pq"], 0, source)

    while not cola_prioridad.is_empty(estructura["pq"]):
        vertice_actual = cola_prioridad.remove(estructura["pq"])
        informacion_actual = mapa.get(estructura["visited"], vertice_actual)
        if informacion_actual["marked"]:
            continue

        informacion_actual["marked"] = True
        arcos = grafo.edges_vertex(my_graph, vertice_actual)
        for posicion in range(lista.size(arcos)):
            conexion = lista.get_element(arcos, posicion)
            peso = arco.weight(conexion)
            if peso < 0:
                raise ValueError("Dijkstra requiere pesos no negativos.")

            vecino = arco.to(conexion)
            informacion_vecino = mapa.get(estructura["visited"], vecino)
            distancia_nueva = informacion_actual["dist_to"] + peso
            if (not informacion_vecino["marked"] and
                    distancia_nueva < informacion_vecino["dist_to"]):
                informacion_vecino["dist_to"] = distancia_nueva
                informacion_vecino["edge_from"] = vertice_actual
                cola_prioridad.insert(
                    estructura["pq"], distancia_nueva, vecino)

    return estructura


def dist_to(key_v, aux_structure):
    """Retorna el costo al destino, o infinito si no existe camino."""
    informacion = mapa.get(aux_structure["visited"], key_v)
    if informacion is None:
        return float("inf")
    return informacion["dist_to"]


def has_path_to(key_v, aux_structure):
    """Indica si el destino tiene una distancia finita desde el origen."""
    return dist_to(key_v, aux_structure) < float("inf")


def path_to(key_v, aux_structure):
    """Construye una pila independiente con el destino en el tope."""
    if not has_path_to(key_v, aux_structure):
        return None

    recorrido = pila.new_stack()
    vertice_actual = key_v
    while vertice_actual != aux_structure["source"]:
        pila.push(recorrido, vertice_actual)
        vertice_actual = mapa.get(
            aux_structure["visited"], vertice_actual)["edge_from"]
    pila.push(recorrido, aux_structure["source"])

    camino = pila.new_stack()
    while not pila.is_empty(recorrido):
        pila.push(camino, pila.pop(recorrido))
    return camino
