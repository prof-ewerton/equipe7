from entities.dinossauro import Dinossauro
from repository.DAO_dinossauro import DAODinossauro


class DinossauroService:

    def __init__(self, dao: DAODinossauro | None = None) -> None:
        self.dao = dao or DAODinossauro()

    def _validar(self, nome, idade, carnivoro, especie) -> Dinossauro:
        if nome is None or nome.strip() == "":
            raise ValueError("Você deve preencher o nome.")
        if not isinstance(idade, int) or isinstance(idade, bool) or idade < 0:
            raise ValueError("A idade deve ser um número inteiro maior ou igual a 0.")
        if not isinstance(carnivoro, bool):
            raise ValueError("O campo carnívoro deve ser verdadeiro ou falso.")
        if especie not in Dinossauro.ESPECIES:
            opcoes = ", ".join(Dinossauro.ESPECIES)
            raise ValueError(f"Espécie inválida. Digite exatamente uma destas: {opcoes}.")
        return Dinossauro(nome=nome.strip(), idade=idade,
                          carnivoro=carnivoro, especie=especie)

    def listar_dinossauros(self) -> list[Dinossauro]:
        return self.dao.find_all()

    def pegar_dinossauro_id(self, dinossauro_id: str) -> Dinossauro | None:
        return self.dao.find_by_id(dinossauro_id)
    
    def pegar_dinossauro_nome(self, dinossauro_nome: str) -> Dinossauro | None:
        return self.dao.find_by_nome(dinossauro_nome)

    def pegar_dinossauro_idade(self, dinossauro_idade: int) -> Dinossauro | None:
        return self.dao.find_by_idade(dinossauro_idade)
    
    def pegar_dinossauro_carnivoro(self, dinossauro_carnivoro: bool) -> Dinossauro | None:
        return self.dao.find_by_carnivoro(dinossauro_carnivoro)
    
    def pegar_dinossauro_especie(self, dinossauro_especie: str) -> Dinossauro | None:
        return self.dao.find_by_especie(dinossauro_especie)
    
    def pagina_dinossauro(self, dino_por_pg : int, dinos_passados : int) -> list[Dinossauro]:
        return self.dao.paginacao_dinossauro(dino_por_pg,dinos_passados)
