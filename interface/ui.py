import sqlite3

from entities.entity import ESPECIALIDADES
from services.service import PesquisadorService


class Ui:

    def __init__(self):

        self.pesquisador_service = PesquisadorService()

        self.MENU_OPTIONS = [
            (3, "Pesquisador", self.menu_pesquisador),
        ]

    def show(self):
        while True:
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

