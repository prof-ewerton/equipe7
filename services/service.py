class Services:

    def __init__(self, dinossauros):
        self.dinossauros = pesquisadores

    def criar_dinossauro(self, nome, idade, carnivoro, especie):
        if nome is None or nome.strip() == "":
            raise ValueError("Você deve preencher o nome")
        dinossauro = (nome.strip(), (especialidade or "").strip(), 0)
        return self.dinossauros.create(dinossauros)

    def listar_dinossauros(self):
        return self.dinossauros.find_all()

    def pegar_dinossauros(self, dinossauros_id):
        return self.dinossauros.find_by_id(dinossauros_id)

    def atualizar_pesquisador(self, nome, idade, carnivoro, especie):
        if nome is None or nome.strip() == "":
            raise ValueError("Você deve preencher o nome")
        atual = self.dinossauros.find_by_id(dinossauros_id)
        if atual is None:
            return False
        dinossauro = (nome.strip(), (especie or "").strip(), atual[3], dinossauro_id)
        return self.dinossauros.update(dinossauro)

    def pegar_dinossauro(self, dinossauro_id):
        if self.dinossauros.find_by_id(dinossauro_id) is None:
            return False
        return self.dinossauros.delete(dinossauro_id)





























class Services:

    def __init__(self, repository: DAOEntity):
        self.repository = repository

    def create(self, title, description):
        if not isinstance(title, str):
            raise ValueError("O item da compra deve ser um texto válido.")

        item_limpo = title.strip()
        if not item_limpo:
            raise ValueError("O item da compra não pode ficar vazio.")

        obs_limpa = description.strip() if isinstance(description, str) else ""

        nova_compra = Compra(item_limpo, obs_limpa, False)
        return self.repository.create(nova_compra)

    def list(self):
        return self.repository.find_all()

    def get(self, task_id):
        if task_id is None:
            raise ValueError("O ID da compra é obrigatório.")

        compra = self.repository.find_by_id(task_id)
        if compra is None:
            raise ValueError(f"Compra com ID {task_id} não encontrada.")

        return compra

    def update(self, task_id, title, description):
        if task_id is None:
            raise ValueError("O ID da compra é obrigatório.")

        compra_atual = self.repository.find_by_id(task_id)
        if compra_atual is None:
            raise ValueError(f"Compra com ID {task_id} não encontrada.")

        if not isinstance(title, str):
            raise ValueError("O item da compra deve ser um texto válido.")

        item_limpo = title.strip()
        if not item_limpo:
            raise ValueError("O item da compra não pode ficar vazio.")

        obs_limpa = description.strip() if isinstance(description, str) else ""

        compra_atualizada = Compra(
            item_limpo,
            obs_limpa,
            compra_atual.concluida,
            task_id,
        )
        return self.repository.update(compra_atualizada)

    def delete(self, task_id):
        if task_id is None:
            raise ValueError("O ID da compra é obrigatório.")

        compra_atual = self.repository.find_by_id(task_id)
        if compra_atual is None:
            raise ValueError(f"Compra com ID {task_id} não encontrada.")

        return self.repository.delete(task_id)

    def complete(self, task_id):
        return self._set_concluida(task_id, True)

    def reopen(self, task_id):
        return self._set_concluida(task_id, False)

    def _set_concluida(self, task_id, concluida):
        if task_id is None:
            raise ValueError("O ID da compra é obrigatório.")

        compra = self.repository.find_by_id(task_id)
        if compra is None:
            raise ValueError(f"Compra com ID {task_id} não encontrada.")

        compra.concluida = concluida
        self.repository.update(compra)
        return compra





