import sqlite3
from database.connection import get_connection
from entities.dinossauro import Dinossauro


class DAODinossauro:

    def _para_entidade(self, linha) -> Dinossauro:
        return Dinossauro(id=linha[0], nome=linha[1], idade=linha[2],
                          carnivoro=bool(linha[3]), especie=linha[4])


    def find_all(self) -> list[Dinossauro]:
        connection = get_connection()
        try:
            linhas = connection.execute(
                "SELECT id, nome, idade, carnivoro, especie FROM dinossauros").fetchall()
            return [self._para_entidade(l) for l in linhas]
        except sqlite3.Error as erro:
            raise RuntimeError("Erro ao consultar o banco de dados.") from erro
        finally:
            connection.close()

    def find_by_id(self, dinossauro_id: int) -> Dinossauro | None:
        connection = get_connection()
        try:
            linha = connection.execute(
                "SELECT id, nome, idade, carnivoro, especie FROM dinossauros WHERE id = ?",
                (dinossauro_id,)).fetchone()
            return self._para_entidade(linha) if linha else None
        except sqlite3.Error as erro:
            raise RuntimeError("Erro ao consultar o banco de dados.") from erro
        finally:
            connection.close()
            
    def find_by_nome(self, dinossauro_nome: str) -> Dinossauro | None:
        connection = get_connection()
        try:
            linha = connection.execute(
                "SELECT id, nome, idade, carnivoro, especie FROM dinossauros WHERE nome = ?",
                (dinossauro_nome,)).fetchone()
            return self._para_entidade(linha) if linha else None
        except sqlite3.Error as erro:
            raise RuntimeError("Erro ao consultar banco de dados.") from erro
        finally:
            connection.close()
        
    def find_by_idade(self, dinossauro_idade: int) -> Dinossauro | None:
        connection = get_connection()
        try:
            linha = connection.execute(
                "SELECT id, nome, idade, carnivoro, especie FROM dinossauros WHERE idade = ?",
                (dinossauro_idade,)).fetchone()
            return self._para_entidade(linha) if linha else None
        except sqlite3.Error as erro:
            raise RuntimeError("Erro ao consultar banco de dados.") from erro
        finally:
            connection.close()
            
    def find_by_carnivoro(self, dinossauro_carnivoro: bool) -> Dinossauro | None:
        connection = get_connection()
        try:
            linha = connection.execute(
                "SELECT id, nome, idade, carnivoro, especie FROM dinossauros WHERE carnivoro = ?",
                (dinossauro_carnivoro,)).fetchone()
            return self._para_entidade(linha) if linha else None
        except sqlite3.Error as erro:
            raise RuntimeError("Erro ao consultar banco de dados.") from erro
        finally:
            connection.close()
    
    def find_by_especie(self, dinossauro_especie: str) -> Dinossauro | None:
        connection = get_connection()
        try:
            linha = connection.execute(
                "SELECT id, nome, idade, carnivoro, especie FROM dinossauros WHERE especie = ?",
                (dinossauro_especie,)).fetchone()
            return self._para_entidade(linha) if linha else None
        except sqlite3.Error as erro:
            raise RuntimeError("Erro ao consultar banco de dados.") from erro
        finally:
            connection.close()
            
    def paginacao_dinossauro(self, dino_por_pg : int, dinos_passados : int) -> list[Dinossauro]:
        connection = get_connection()
        try:
            linha = connection.execute(
                "SELECT * FROM dinossauros LIMIT ? OFFSET ?",
                (dino_por_pg, dinos_passados,)).fetchone()
            return self._para_entidade(linha) if linha else None
        except sqlite3.Error as erro:
            raise RuntimeError("Erro ao consultar banco de dados.") from erro
        finally:
            connection.close()