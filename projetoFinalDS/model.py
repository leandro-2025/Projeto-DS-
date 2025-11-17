# model.py
import mysql.connector
from db_config import db_config

class ItemEstoque:
    def __init__(self, codigo, nome, quantidade, preco, id=None):
        self.id = id
        self.codigo = codigo
        self.nome = nome
        self.quantidade = int(quantidade)
        self.preco = float(preco)

    @staticmethod
    def conectar():
        return mysql.connector.connect(**db_config)

    def salvar(self):
        conn = self.conectar()
        cursor = conn.cursor()
        if self.id:
            cursor.execute("""
                UPDATE estoque SET codigo=%s, nome=%s, quantidade=%s, preco=%s
                WHERE id=%s
            """, (self.codigo, self.nome, self.quantidade, self.preco, self.id))
        else:
            cursor.execute("""
                INSERT INTO estoque (codigo, nome, quantidade, preco)
                VALUES (%s, %s, %s, %s)
            """, (self.codigo, self.nome, self.quantidade, self.preco))
            self.id = cursor.lastrowid
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def todos():
        conn = ItemEstoque.conectar()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM estoque ORDER BY nome")
        itens = cursor.fetchall()
        cursor.close()
        conn.close()
        return itens

    @staticmethod
    def por_id(id):
        conn = ItemEstoque.conectar()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM estoque WHERE id = %s", (id,))
        item = cursor.fetchone()
        cursor.close()
        conn.close()
        return item

    @staticmethod
    def deletar(id):
        conn = ItemEstoque.conectar()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM estoque WHERE id = %s", (id,))
        conn.commit()
        cursor.close()
        conn.close()