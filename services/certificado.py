from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os

pasta = "certificados"

fonte = pdfmetrics.registerFont(TTFont("PixelFonte", "utils/PixelFonte.otf"))

def tamanho_texto(texto, fonte, tamanho, largura_max):
    while pdfmetrics.stringWidth(texto, fonte, tamanho) > largura_max and tamanho > 10:
        tamanho -= 1
    return tamanho

def criar_pdf(usuario_id, nome, organizacao_id, organizacao, presencas, data):
    os.makedirs(pasta, exist_ok=True)
    caminho = os.path.join(pasta, f"certificado_{usuario_id}_{organizacao_id}.pdf")

    largura, altura = landscape(A4)
    cnv = canvas.Canvas(caminho, pagesize=landscape(A4))
    largura_max = largura - 120

    cnv.setLineWidth(4)
    cnv.rect(30, 30, largura - 60, altura - 60)
    cnv.setLineWidth(1)
    cnv.rect(40, 40, largura - 80, altura - 80)

    cnv.setFont("PixelFonte", 40)
    cnv.drawCentredString(largura/2, altura - 130, "CERTIFICADO")

    cnv.setFont("PixelFonte", 18)
    cnv.drawCentredString(largura/2, altura - 240, "Certificamos que")

    tamanho_nome = tamanho_texto(nome, "PixelFonte", 30, largura_max)
    cnv.setFont("PixelFonte", tamanho_nome)
    cnv.drawCentredString(largura/2, altura - 290, nome)

    if presencas == 1:
        texto = "participou de 1 atividade da organização"
    else:
        texto = f"participou de {presencas} atividades da organização"

    cnv.setFont("PixelFonte", 18)
    cnv.drawCentredString(largura/2, altura - 340, texto)

    tamanho_org = tamanho_texto(organizacao, "PixelFonte", 22, largura_max)
    cnv.setFont("PixelFonte", tamanho_org)
    cnv.drawCentredString(largura/2, altura - 375, organizacao)

    cnv.setFont("PixelFonte", 14)
    cnv.drawCentredString(largura/2, 90, f"Emitido em {data} pela plataforma Trilha")    

    cnv.save()
    return caminho
