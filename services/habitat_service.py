from database.connection import get_connection
from entities.habitat import Habitat

class HabitatService:
    def __init__(self, habitat):
        self.habitat = habitat
    def criar_habitat(self, nome, capacidade, seguro, bioma):
        if nome is None or nome.strip() == "":
            raise ValueError("Você deve preencher o nome")
        habitat = (nome.strip(), (bioma or "").strip(), 0)
        return self.create(habitat)

    def listar_habitat(self):
        return self.habitats.find_all()

    def pegar_habitat(self, habitat_id):
        return self.habitats.find_by_id(habitat_id)

    def atualizar_habitat(self, nome, capacidade, seguro, bioma, id):
        conexao = get_connection()
        try:
            cursor = conexao.cursor()
           
            nome_limpo = nome.strip()
            if nome_limpo is None:
                raise ValueError("Nome é obrigatório")
            
            capacidade_limpo = int(capacidade)
            if capacidade_limpo is None:
                raise ValueError("Capacidade é obrigatório")
            
            seguro_preparado = bool(seguro)
            
            if seguro is None:
                raise ValueError("Atributo seguro é obrigatório")
          
            bioma_limpo = bioma.strip()
            if bioma_limpo is None:
                raise ValueError("bioma é obrigatório")
            
            id_preparado = int(id)
            
        
            cursor.execute(
                    """
                    UPDATE habitat
                    SET nome = ?, capacidade = ?, seguro = ?, bioma = ?
                    WHERE id = ?
                    """,
                    (nome_limpo, capacidade_limpo, seguro, bioma_limpo, id_preparado),
                )
            connection.commit()
            
            return cursor.rowcount > 0
        finally:
            connection.close()
                
                
                        
                
                
                             
        
        
 