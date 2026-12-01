import sqlite3

class MensagemRepository:
    def inserir(self, organizacao_id, usuario_id, texto, data_hora):
        conn = sqlite3.connect('database/trilha.db')
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO mensagens (organizacao_id, usuario_id, texto, data_hora)
            VALUES (?, ?, ?, ?)
        ''', (organizacao_id, usuario_id, texto, data_hora))
        conn.commit()
        conn.close()

    def buscar_por_id(self, mensagem_id):
        conn = sqlite3.connect('database/trilha.db')
        conn.row_factory = sqlite3.Row
        mensagem = conn.execute('''
            SELECT * FROM mensagens WHERE id = ?
        ''', (mensagem_id,)
        ).fetchone()
        conn.close()
        return mensagem

    def listar_por_organizacao(self, organizacao_id):
        conn = sqlite3.connect('database/trilha.db')
        conn.row_factory = sqlite3.Row
        mensagens = conn.execute(
            '''SELECT m.id, m.usuario_id, m.texto, m.data_hora, 
            COALESCE(u.nome, 'Usuário Removido') AS autor
            FROM mensagens m
            LEFT JOIN usuarios u ON u.id = m.usuario_id
            WHERE m.organizacao_id = ?
            ORDER BY m.data_hora DESC, m.id DESC''', (organizacao_id,)
        ).fetchall()
        conn.close()
        return mensagens

    def atualizar(self, mensagem_id, texto):
        conn = sqlite3.connect('database/trilha.db')
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE mensagens SET texto = ? WHERE id = ?
        ''', (texto, mensagem_id))
        conn.commit()
        conn.close()

    def excluir(self, mensagem_id):
        conn = sqlite3.connect('database/trilha.db')
        cursor = conn.cursor()
        cursor.execute('''
            DELETE FROM mensagens WHERE id = ?
        ''', (mensagem_id,))
        conn.commit()
        conn.close()