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
