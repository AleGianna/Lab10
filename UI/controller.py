import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info:
        - Numero di Filiali presenti
        - Numero di Collegamenti
        - Lista di Collegamenti che superano l'importo indicato come soglia
        """
        valore_inserito = self._view.importo_medio_minimo.value

        # Controllo che il campo non sia vuoto
        if valore_inserito is None or valore_inserito.strip() == "":
            self._view.show_alert("Inserire un importo medio minimo valido.")
            return

        # Controllo che sia un numero valido (accetta anche eventuale virgola)
        try:
            soglia = float(valore_inserito.replace(",", "."))
        except ValueError:
            self._view.show_alert("L'importo inserito deve essere un valore numerico.")
            return

        if soglia < 0:
            self._view.show_alert("L'importo inserito non può essere negativo.")
            return

        # Costruzione del grafo
        self._model.costruisci_grafo(soglia)

        # Pulizia della ListView prima di popolarla
        self._view.lista_visualizzazione.controls.clear()

        num_nodi = self._model.get_num_nodes()
        num_archi = self._model.get_num_edges()
        archi = self._model.get_all_edges()

        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di Filiali: {num_nodi}", weight=ft.FontWeight.BOLD)
        )
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di Collegamenti: {num_archi}", weight=ft.FontWeight.BOLD)
        )

        if not archi:
            self._view.lista_visualizzazione.controls.append(
                ft.Text("Nessun collegamento trovato con importo medio maggiore o uguale alla soglia.")
            )
        else:
            for f1, f2, dati in archi:
                peso = dati["weight"]
                self._view.lista_visualizzazione.controls.append(
                    ft.Text(f"{f1} <-> {f2} | Importo medio: {peso:.2f} €")
                )

        self._view.update()