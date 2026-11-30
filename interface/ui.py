
from entities.dinossauro import Dinossauro
from services.service import DinossauroService


import sqlite3

from entities.entity import ESPECIALIDADES
from services.service import PesquisadorService


class Ui:

    def __init__(self):
        self.dinossauro_service = DinossauroService()
        self.MENU_OPTIONS = [
            (1, "Dinossauros", self.menu_dinossauro),


        self.pesquisador_service = PesquisadorService()
            ]

        self.pesquisador_service = PesquisadorService()

        self.pesquisador_service = PesquisadorService()

        self.MENU_OPTIONS = [
            (3, "Pesquisador", self.menu_pesquisador),
        ]

    def show(self):
        while True:
            print("\n===== PARQUE JURÁSSICO =====")

            print("\n===== TEMA DA EQUIPE =====")

            for number, description, action in self.MENU_OPTIONS:
                print(f"{number} - {description}")
            print("0 - Sair")

            option = input("Escolha uma opção: ")

            if option == "0":
                print("Encerrando...")
                break

            selected = False
            for item in self.MENU_OPTIONS:
                if str(item[0]) == option:
                    item[2]()
                    selected = True
                    break

            if not selected:
                print("Opção inválida. Tente novamente.")


    def menu_dinossauro(self):
        while True:
            print("\n===== DINOSSAUROS =====")
            print("1 - Cadastrar dinossauro")
            print("2 - Listar dinossauros")
            print("3 - Listar dinossauros por id")
            print("4 - Listar dinossauros por nome")
            print("5 - Listar dinossauros por idade")
            print("6 - Listar dinossauros por alimentação")
            print("7 - Listar dinossauros por especie")
            print("8 - Paginação de dinossauros")
            print("0 - Voltar")
            option = input("Escolha uma opção: ")

            if option == "1":
                self.cadastrar_dinossauro()
            elif option == "2":
                self.listar_dinossauros()
            elif option == "3":
                dino_id = input("Digite o id: ")
                self.pegar_dinossauro_id(dino_id)
            elif option == "4":
                dino_nome = input("Digite o nome: ")
                self.pegar_dinossauro_nome(dino_nome)
            elif option == "5":
                dino_idade = input("Digite a idade: ")
                self.pegar_dinossauro_idade(dino_idade)
            elif option == "6":
                dino_carnivoro = input(_ler_booleano("É carnivoro: "))
                self.pegar_dinossauro_carnivoro(dino_carnivoro)
            elif option == "7":
                dino_especie = input("Digite a especie: ")
                self.pegar_dinossauro_especie(dino_especie)
            elif option == "8":
                dino_por_pg = input("Quantos registros por página: ")
                self.paginacao(dino_por_pg)
            elif option == "0":
                break
            else:
                print("Opção inválida. Tente novamente.")

    def _ler_idade(self) -> int:
        while True:
            try:
                return int(input("Idade (número inteiro): "))
            except ValueError:
                print("Digite um número inteiro válido.")

    def _ler_booleano(self, pergunta: str) -> bool:
        while True:
            resposta = input(f"{pergunta} (s/n): ").strip().lower()
            if resposta == "s":
                return True
            if resposta == "n":
                return False
            print("Responda apenas com 's' ou 'n'.")

    def cadastrar_dinossauro(self):
        print("\n--- Cadastro de dinossauro ---")
        nome = input("Nome: ")
        idade = self._ler_idade()
        carnivoro = self._ler_booleano("É carnívoro?")
        print("Espécies permitidas: " + ", ".join(Dinossauro.ESPECIES))
        especie = input("Espécie (digite exatamente como acima): ")

        try:
            self.dinossauro_service.criar_dinossauro(nome, idade, carnivoro, especie)
            print("Dinossauro cadastrado com sucesso!")
        except ValueError as erro:
            print(f"Cadastro não realizado: {erro}")
        except RuntimeError as erro:
            print(f"Erro: {erro}")

    def listar_dinossauros(self):
        try:
            dinossauros = self.dinossauro_service.listar_dinossauros()
        except RuntimeError as erro:
            print(f"Erro: {erro}")
            return
        if not dinossauros:
            print("Nenhum dinossauro cadastrado.")
            return
        for d in dinossauros:
            tipo = "carnívoro" if d.carnivoro else "herbívoro"
            print(f"{d.id} - {d.nome}, {d.idade} anos, {tipo}, {d.especie}")
            
    def pegar_dinossauro_id(self, dinossauro_id: str):
        try:
            dinossauros = self.dinossauro_service.listar_dinossauros()
        except RuntimeError as erro:
            print(f"Erro: {erro}")
            return
        if not dinossauros:
            print("Nenhum dinossauro cadastrado.")
            return
        for d in dinossauros:
            if d.id == dinossauro_id:
                tipo = "carnívoro" if d.carnivoro else "herbívoro"
                print(f"{d.id} - {d.nome}, {d.idade} anos, {tipo}, {d.especie}")
                
    def pegar_dinossauro_nome(self, dinossauro_nome: str):
        try:
            dinossauros = self.dinossauro_service.listar_dinossauros()
        except RuntimeError as erro:
            print(f"Erro: {erro}")
            return
        if not dinossauros:
            print("Nenhum dinossauro cadastrado.")
            return
        for d in dinossauros:
            if d.nome == dinossauro_nome:
                tipo = "carnívoro" if d.carnivoro else "herbívoro"
                print(f"{d.id} - {d.nome}, {d.idade} anos, {tipo}, {d.especie}")
                
    def pegar_dinossauro_idade(self, dinossauro_idade: int):
        try:
            dinossauros = self.dinossauro_service.listar_dinossauros()
        except RuntimeError as erro:
            print(f"Erro: {erro}")
            return
        if not dinossauros:
            print("Nenhum dinossauro cadastrado.")
            return
        for d in dinossauros:
            if d.idade == dinossauro_idade:
                tipo = "carnívoro" if d.carnivoro else "herbívoro"
                print(f"{d.id} - {d.nome}, {d.idade} anos, {tipo}, {d.especie}")
                
    def pegar_dinossauro_carnivoro(self, dinossauro_carnivoro: bool):
        try:
            dinossauros = self.dinossauro_service.listar_dinossauros()
        except RuntimeError as erro:
            print(f"Erro: {erro}")
            return
        if not dinossauros:
            print("Nenhum dinossauro cadastrado.")
            return
        for d in dinossauros:
            if d.carnivoro == dinossauro_carnivoro:
                tipo = "carnívoro" if d.carnivoro else "herbívoro"
                print(f"{d.id} - {d.nome}, {d.idade} anos, {tipo}, {d.especie}")
                
    def pegar_dinossauro_especie(self, dinossauro_especie: str):
        try:
            dinossauros = self.dinossauro_service.listar_dinossauros()
        except RuntimeError as erro:
            print(f"Erro: {erro}")
            return
        if not dinossauros:
            print("Nenhum dinossauro cadastrado.")
            return
        for d in dinossauros:
            if d.especie == dinossauro_especie:
                tipo = "carnívoro" if d.carnivoro else "herbívoro"
                print(f"{d.id} - {d.nome}, {d.idade} anos, {tipo}, {d.especie}")

    def paginacao(self, registro_por_pg : int):
        
        dinossauros = self.dinossauro_service.listar_dinossauros()
        pg_atual = 1
        registros_totais = sum(dinossauros)
        dinos_passados = 0
        
        while True:
            print("------------------paginação----------------")
            print(f"---registros totais: {registros_totais}---")
            print(f"---------pagina atual: {pg_atual}---------")
            pagina = self.dinossauro_service.pagina_dinossauro(registro_por_pg,dino_passados)
            print(pagina)
            
            mudar_pg = input("digite P para proxima pagina, A para a anterior ou S para sair da paginação: ")
            
            if mudar_pg == "P":
                dinos_passados = dinos_passados + registro_por_pg
                pg_atual = pg_atual + 1
            elif mudar_pg == "A":
                dinos_passados = dinos_passados - registro_por_pg
                pg_atual = pg_atual - 1
            elif mudar_pg == "S":
                break
            else:
                print("opção invalida")


    def menu_pesquisador(self):
        print("\n===== PESQUISADOR =====")
        print("Cadastro de pesquisador")

        nome = self.pedir("Nome: ", self.pesquisador_service.validar_nome)
        idade = self.pedir("Idade: ", self.pesquisador_service.validar_idade)
        ativo = self.pedir("Ativo (s/n): ", self.pesquisador_service.validar_ativo)
        especialidade = self.pedir(
            f"Especialidade ({', '.join(ESPECIALIDADES)}): ",
            self.pesquisador_service.validar_especialidade,)

        try:
            pesquisador = self.pesquisador_service.cadastrar(nome, idade, ativo, especialidade)
            print(f"Pesquisador cadastrado com sucesso! (id {pesquisador.id})")
        except (ValueError, sqlite3.Error) as erro:
            print(f"Não foi possível cadastrar: {erro}")

    def menu_pesquisador(self):
        print("\n===== PESQUISADOR =====")
        
        print("Cadastrar [1]")
        print("Deletar [2]")
        print("Deletar por lotes [3]")
        operacao = int(input("Operação: "))

        if operacao == 1:
            print("==Cadastro de pesquisador==")

            nome = self.pedir("Nome: ", self.pesquisador_service.validar_nome)
            idade = self.pedir("Idade: ", self.pesquisador_service.validar_idade)
            ativo = self.pedir("Ativo (s/n): ", self.pesquisador_service.validar_ativo)
            especialidade = self.pedir(f"Especialidade ({', '.join(ESPECIALIDADES)}): ",
            self.pesquisador_service.validar_especialidade,)

            try:
                pesquisador = self.pesquisador_service.cadastrar(nome, idade, ativo, especialidade)
                print(f"Pesquisador cadastrado com sucesso! (id {pesquisador.id})")
            except (ValueError, sqlite3.Error) as erro:
                print(f"Não foi possível cadastrar: {erro}")

        elif operacao == 2:
            print("==Deletar pesquisador==")
            id = self.pedir("Id: ", self.pesquisador_service.deletar_pesquisadores)
            
            try:
                pesquisador = self.pesquisador_service.deletar_pesquisadores(id)
                print("Pesquisador deletado com sucesso!")
            except (ValueError, sqlite3.Error) as erro:
                print(f"Não foi possível deletar: {erro}")
                
        elif operacao == 3:
            print("==Deletar por lotes==")
            tipo = int(input("Tipo (int [1] /bool [2]): "))
            if tipo == 1:
                print("==Deletar por lote int==")
                idade_escolhida = self.pedir("Idades para deletar: ", self.pesquisador_service.deleta_por_int)
            
            try:
                pesquisadores = self.pesquisador_service.deleta_por_int(idade_escolhida)
                print("Pesquisadores deletado com sucesso!")
            except (ValueError, sqlite3.Error) as erro:
                print(f"Não foi possível deletar: {erro}")
                
            else:
                print("==Deletar por lote bool==")
                bool_escolhido = self.pedir("Idades para deletar: ", self.pesquisador_service.deleta_por_int)
            
            try:
                pesquisadores = self.pesquisador_service.deleta_por_int(bool_escolhido)
                print("Pesquisadores deletado com sucesso!")
            except (ValueError, sqlite3.Error) as erro:
                print(f"Não foi possível deletar: {erro}")


    @staticmethod
    def pedir(mensagem, validador):
        while True:
            try:
                return validador(input(mensagem))
            except ValueError as erro:
                print(f"Valor inválido: {erro}")


