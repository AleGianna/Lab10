from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = {}
        self._bonifici = {}
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        # Svuota il grafo precedente (utile se l'utente clicca più volte il pulsante)
        self.G.clear()

        # Carica filiali e bonifici dal DAO
        self._nodes = DAO.get_filiali()
        self._bonifici = DAO.get_bonifici()

        # Aggiungi tutte le filiali (oggetti Filiale) come nodi
        self.G.add_nodes_from(self._nodes.values())

        # Raggruppa i bonifici per coppia non orientata: {(min_id, max_id): [somma_importi, conteggio]}
        aggregati = {}
        for bonifico in self._bonifici.values():
            a = bonifico.id_filiale_origine
            b = bonifico.id_filiale_destinazione

            # Ignora eventuali bonifici verso la stessa filiale
            if a == b:
                continue

            chiave = (min(a, b), max(a, b))
            if chiave not in aggregati:
                aggregati[chiave] = [0.0, 0]

            aggregati[chiave][0] += float(bonifico.importo)
            aggregati[chiave][1] += 1

        # Calcola la media e aggiungi gli archi >= threshold usando gli oggetti Filiale come nodi
        for (id1, id2), (somma, conteggio) in aggregati.items():
            media = somma / conteggio
            if media >= threshold:
                f1 = self._nodes.get(id1)
                f2 = self._nodes.get(id2)
                if f1 is not None and f2 is not None:
                    self.G.add_edge(f1, f2, weight=media)

    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        return list(self.G.edges(data=True))