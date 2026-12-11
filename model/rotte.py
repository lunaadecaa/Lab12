from dataclasses import dataclass

@dataclass()
class Rotta:
    id_magazzino1:int
    id_magazzino2:int
    distanza:float
    tipo_strada:str
    anno:int



    """def __str__(self):
        return f"{self.nome}({self.localita})"

    def __repr__(self):
        return f"{self.nome}({self.localita})"""

    def __eq__(self, other):
        return isinstance(other, Rotta) and self.id == other.id

    def __hash__(self):
        return hash(self.id)