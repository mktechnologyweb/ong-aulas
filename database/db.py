import mysql.connector

class Database:

    def connect(self):
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="educafuturo",
            connection_timeout=300
        )

    def execute(self, sql, params=None):
        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute(sql, params or ())
        conn.commit()

        cursor.close()
        conn.close()

    def query(self, sql, params=None):
        conn = self.connect()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(sql, params or ())
        result = cursor.fetchall()

        cursor.close()
        conn.close()

        return result