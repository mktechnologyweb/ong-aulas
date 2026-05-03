from database.db import Database

class Aula:
    def __init__(self):
        self.db = Database()

    def get_aula_completa(self, aula_id):

        aula = self.db.query(
            "SELECT * FROM aulas WHERE id=%s",
            (aula_id,)
        )

        teoria = self.db.query(
            "SELECT * FROM teoria WHERE aula_id=%s",
            (aula_id,)
        )

        pratica = self.db.query(
            "SELECT * FROM pratica WHERE aula_id=%s ORDER BY ordem",
            (aula_id,)
        )

        atividades = self.db.query(
            "SELECT * FROM atividades WHERE aula_id=%s",
            (aula_id,)
        )

        return {
            "aula": aula[0] if aula else {},
            "teoria": teoria[0] if teoria else {},
            "pratica": pratica,
            "atividades": atividades
        }