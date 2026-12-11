import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        self._nodes=[]
        self._edges=[]
        self.G = nx.Graph()

    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """

        self.G.clear()
        self._nodes=DAO.get_magazzini()
        self.G.add_nodes_from(self._nodes.values())
        archi= DAO.get_rotte()
        coppie=[]
        for (a,b) in archi.items():
            if b.anno<=year:
                h1=self._nodes[a[0]]
                h2=self._nodes[a[1]]
                if (h1,h2) not in coppie:
                    coppie.append((h1,h2))
                    if b.tipo_strada=="autostrada":
                        self.G.add_edge(h1,h2,peso=float(b.distanza)*1)
                        self._edges.append((h1,h2,float(b.distanza)*1))
                    elif b.tipo_strada=="statale":
                        self.G.add_edge(h1,h2,peso=float(b.distanza)*1.5)
                        self._edges.append((h1,h2, float(b.distanza) * 1.5))

                    elif b.tipo_strada=="sterrata":
                        self.G.add_edge(h1,h2,peso=float(b.distanza)*2)
                        self._edges.append((h1,h2, float(b.distanza) * 2))







    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        min=float("inf")
        max=-1
        for i in self._edges:
            min= i[2] if i[2] < min else min
            max=i[2] if i[2] > max else max

        return min,max

    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        piu=0
        meno=0
        for i in self._edges:
            if soglia > i[2]:
                piu+=1
            elif soglia < i[2]:
                meno+=1
        return piu,meno

    """Implementare la parte di ricerca del cammino minimo"""
    def facile(self,soglia):
        """for h1,h2 in self._edges:
            if h1!=h2 :
                nx.shortest_simple_paths"""
        return

    def ricorsivo(self, soglia, sol_parziale, mi, conto, sol_ottimale):
        if mi>conto and len(sol_parziale)>2:
            mi=conto
            sol_ottiamale=sol_parziale

        for arco in self._edges:
            if arco[2]>soglia:
                sol_parziale.append((arco[0],arco[1]))
                conto+=arco [2]
                sol_parz,mi=self.ricorsivo(soglia, sol_parziale, mi, conto, sol_ottimale)
            sol_parziale.pop()
            conto-=arco [2]


        return sol_parziale, mi

