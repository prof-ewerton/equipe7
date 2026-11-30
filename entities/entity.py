class Entity:
    def __init__ (
        self,
        nome : str = '',
        idade : str = '',
        carnivoro : bool = False,
        especie : str = '',
        id : str | None : None,
    ) -> None:
        super().__init__(id=id)
        self.nome = nome,
        self.idade = idade,
        self.carnivoro,
        self.especie = especie
        
        def __repr__(self) -> str:
        return (
            f"Dinosssauro(id={self.id}, nome={self.nome!r}"
            f"idade={self.idade!r}, carnivoro={self.carnivoro!r}, especie={self.especie}"
        )

ESPECIALIDADES = ("Arqueologia", "Paleontologia", "Museologia")


class Pesquisador:
    def __init__(self, nome, idade, ativo, especialidade, id=None):
        self.id = id
        self.nome = nome
        self.idade = idade
        self.ativo = ativo
        self.especialidade = especialidade

    def __repr__(self):
        return (f"Pesquisador(id={self.id}, nome={self.nome!r}, idade={self.idade}, "
            f"ativo={self.ativo}, especialidade={self.especialidade!r})")
