

from entities.dinossauro import Dinossauro
from repository.DAO_dinossauro import DAODinossauro

class DinossauroService:

ESPECIALIDADES = ("Arqueologia", "Paleontologia", "Museologia")


class Services:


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


class PesquisadorService:
    def validar_nome(self, nome):
        if nome is None or nome.strip() == "":
            raise ValueError("O nome não pode ser vazio nem conter apenas espaços.")
        return nome.strip()

    def validar_idade(self, idade):
        try:
            valor = int(str(idade).strip())
        except ValueError:
            raise ValueError("A idade deve ser um número inteiro.")
        if valor < 0:
            raise ValueError("A idade não pode ser negativa.")
        return valor

    def validar_ativo(self, ativo):
        texto = str(ativo).strip().lower()
        if texto in ("s", "sim", "true", "1"):
            return True
        if texto in ("n", "nao", "não", "false", "0"):
            return False
        raise ValueError("Digite 's' para sim ou 'n' para não.")

class PesquisadorService:
    def validar_nome(self, nome):
        if nome is None or nome.strip() == "":
            raise ValueError("O nome não pode ser vazio nem conter apenas espaços.")
        return nome.strip()


    def validar_especialidade(self, especialidade):
        valor = (especialidade or "").strip()
        if valor not in ESPECIALIDADES:
            raise ValueError(
                "Especialidade inválida. Opções: " + ", ".join(ESPECIALIDADES) + "."
            )
        return valor

    def cadastrar(self, nome, idade, ativo, especialidade):
        pesquisador = Pesquisador(
            self.validar_nome(nome),
            self.validar_idade(idade),
            self.validar_ativo(ativo),
            self.validar_especialidade(especialidade),
        )


    def validar_idade(self, idade):
        try:
            valor = int(str(idade).strip())
        except ValueError:
            raise ValueError("A idade deve ser um número inteiro.")
        if valor < 0:
            raise ValueError("A idade não pode ser negativa.")
        return valor

    def validar_ativo(self, ativo):
        texto = str(ativo).strip().lower()
        if texto in ("s", "sim", "true", "1"):
            return True
        if texto in ("n", "nao", "não", "false", "0"):
            return False

        raise ValueError("Digite 's' para sim ou 'n' para não.")

    def validar_especialidade(self, especialidade):
        valor = (especialidade or "").strip()
        if valor not in ESPECIALIDADES:
            raise ValueError(
                "Especialidade inválida. Opções: " + ", ".join(ESPECIALIDADES) + "."
            )
        return valor

    def cadastrar(self, nome, idade, ativo, especialidade):
        pesquisador = Pesquisador(
            self.validar_nome(nome),
            self.validar_idade(idade),
            self.validar_ativo(ativo),
            self.validar_especialidade(especialidade),
        )

        return self.dinossauros.delete(dinossauro_id)

class PesquisadorService:

   def deleta_por_int (self, idade_escolhida):
        connection = get_db_connection()
        try:
            cursor = connection.execute("DELETE FROM pesquisadores WHERE idade = ?",
            (idade_escolhida,)    )
            quantidade = cursor.rowcount
            connection.commit()
            print("Quantidade de registros excluídos:", quantidade)
                
        except sqlite3.Error:
            connection.rollback()
            raise
        finally:
            connection.close()
        
        
   def deleta_por_bool (self, bool_escolhido):
        connection = get_db_connection()
        try:
            cursor = connection.execute("DELETE FROM pesquisadores WHERE ativo = ?",
            (bool_escolhido,)    )
            quantidade = cursor.rowcount
            connection.commit()
            print("Quantidade de registros excluídos:", quantidade)
                
        except sqlite3.Error:
            connection.rollback()
            raise
        finally:
            connection.close()
      
   def deletar_pesquisador(self, pesquisador_id):
        if self.pesquisadores.find_by_id(pesquisador_id) is None:
            return False
        return self.pesquisadores.delete(pesquisador_id)
    
   def validar_nome(self, nome):
        if nome is None or nome.strip() == "":
            raise ValueError("O nome não pode ser vazio nem conter apenas espaços.")
        return nome.strip()


   def validar_idade(self, idade):
        try:
            valor = int(str(idade).strip())
        except ValueError:
            raise ValueError("A idade deve ser um número inteiro.")
        if valor < 0:
            raise ValueError("A idade não pode ser negativa.")
        return valor

   def validar_ativo(self, ativo):
        texto = str(ativo).strip().lower()
        if texto in ("s", "sim", "true", "1"):
            return True
        if texto in ("n", "nao", "não", "false", "0"):
            return False
        raise ValueError("Digite 's' para sim ou 'n' para não.")

   def validar_especialidade(self, especialidade):
        valor = (especialidade or "").strip()
        if valor not in ESPECIALIDADES:
            raise ValueError(
                "Especialidade inválida. Opções: " + ", ".join(ESPECIALIDADES) + "."
            )
        return valor

   def cadastrar(self, nome, idade, ativo, especialidade):
        pesquisador = Pesquisador(
            self.validar_nome(nome),
            self.validar_idade(idade),
            self.validar_ativo(ativo),
            self.validar_especialidade(especialidade),
        )

        connection = get_db_connection()
        try:
            cursor = connection.execute(
                "INSERT INTO pesquisadores (nome, idade, ativo, especialidade) "
                "VALUES (?, ?, ?, ?)",
                (pesquisador.nome, pesquisador.idade, pesquisador.ativo, pesquisador.especialidade),
            )
            connection.commit()
            pesquisador.id = cursor.lastrowid
            return pesquisador
        except sqlite3.Error:
            connection.rollback()
            raise
        finally:
            connection.close()



