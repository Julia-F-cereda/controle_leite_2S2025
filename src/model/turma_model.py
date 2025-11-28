from conexao import criar_conexao
class Turma_model():
    def inserir_t(self, nome, padrinho) ->bool:
        conexao, cursor = criar_conexao()
        