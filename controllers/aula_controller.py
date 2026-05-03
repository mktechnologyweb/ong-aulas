from models.aula import Aula

class AulaController:

    def __init__(self):
        self.model = Aula()

    def get_aula(self, aula_id):
        return self.model.get_aula_completa(aula_id)