from dataclasses import dataclass
from model.filiale import Filiale


@dataclass
class Collegamento:
    """
    Rappresenta un collegamento non orientato tra due filiali,
    pesato sull'importo medio dei bonifici scambiati in entrambe le direzioni.
    """
    filiale_1: Filiale
    filiale_2: Filiale
    importo_medio: float

    def __str__(self) -> str:
        return f"{self.filiale_1} <-> {self.filiale_2} | Importo medio: {self.importo_medio:.2f} €"

    def __repr__(self) -> str:
        return (
            f"Collegamento(filiale_1={self.filiale_1!r}, "
            f"filiale_2={self.filiale_2!r}, "
            f"importo_medio={self.importo_medio:.2f})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Collegamento):
            return False
        return frozenset((self.filiale_1, self.filiale_2)) == frozenset(
            (other.filiale_1, other.filiale_2)
        )

    def __hash__(self) -> int:
        return hash(frozenset((self.filiale_1, self.filiale_2)))