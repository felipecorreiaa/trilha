from datetime import datetime
from repositories.mensagem_repository import MensagemRepository
from repositories.organizacoes_repository import OrganizacoesRepository

TEXTO_MAXIMO = 280

class MensagemController:
    def __init__(self):
        self.mensagem_repository = MensagemRepository()
        self.organizacoes_repository = OrganizacoesRepository()

    def validar(self, texto):
        if not texto.strip():
            return "A mensagem não pode estar vazia."
        if len(texto.strip()) > TEXTO_MAXIMO:
            return f"A mensagem deve ter até {TEXTO_MAXIMO} caracteres."
        return None

    def publicar(self, organizacao_id, usuario_id, texto):
        erro = self.validar(texto)
        if erro:
            return False, erro
        if not self.organizacoes_repository.buscar_por_id(organizacao_id):
            return False, "Organização não encontrada."
        data_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.mensagem_repository.inserir(organizacao_id, usuario_id, texto.strip(), data_hora)
        return True, "Mensagem publicada."

    def listar_por_organizacao(self, organizacao_id):
        return self.mensagem_repository.listar_por_organizacao(organizacao_id)

    def editar(self, mensagem_id, usuario_id, texto):
        mensagem = self.mensagem_repository.buscar_por_id(mensagem_id)
        if not mensagem:
            return False, "Mensagem não encontrada."
        if mensagem['usuario_id'] != usuario_id:
            return False, "Você só pode editar as suas mensagens."
        erro = self.validar(texto)
        if erro:
            return False, erro
        self.mensagem_repository.atualizar(mensagem_id, texto.strip())
        return True, "Mensagem editada."

    def excluir(self, mensagem_id, usuario_id):
        mensagem = self.mensagem_repository.buscar_por_id(mensagem_id)
        if not mensagem:
            return False, "Mensagem não encontrada."

        autor = mensagem['usuario_id'] == usuario_id
        gestor = False
        organizacao = self.organizacoes_repository.buscar_por_id(mensagem['organizacao_id'])
        if organizacao:
            gestor = organizacao['gestor_id'] == usuario_id

        if not autor and not gestor:
            return False, "Você só pode excluir as suas mensagens."
        self.mensagem_repository.excluir(mensagem_id)
        return True, "Mensagem excluída."