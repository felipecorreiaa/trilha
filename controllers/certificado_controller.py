from datetime import date
from repositories.inscricao_repository import InscricaoRepository
from services.certificado import criar_pdf

PRESENCAS_MINIMAS = 1

class CertificadoController:
    def __init__(self):
        self.inscricao_repository = InscricaoRepository()

    def emitir(self, usuario, organizacao):
        presencas = self.inscricao_repository.contar_presencas(usuario['id'], organizacao['id'])
        if presencas < PRESENCAS_MINIMAS:
            mensagem = f"Você não tem nenhuma presença."
            return False, mensagem, None

        caminho = criar_pdf(
            usuario_id=usuario['id'],
            nome=usuario['nome'],
            organizacao_id=organizacao['id'],
            organizacao=organizacao['nome'],
            presencas=presencas,
            data=date.today().strftime("%d/%m/%Y"),
        )
        return True, "Certificado emitido com sucesso.", caminho