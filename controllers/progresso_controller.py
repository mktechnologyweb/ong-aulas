from models.progresso import Progresso

class ProgressoController:

    def __init__(self):
        self.model = Progresso()

    def teoria(self, user_id, aula_id):
        self.model.salvar_teoria(user_id, aula_id)

    def pratica(self, user_id, aula_id):
        self.model.salvar_pratica(user_id, aula_id)

    def atividade(self, user_id, aula_id, acertos, total):
        self.model.salvar_atividade(user_id, aula_id, acertos, total)