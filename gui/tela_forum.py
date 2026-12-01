import customtkinter as ctk
from datetime import datetime
from tkinter import messagebox
from controllers.mensagem_controller import MensagemController

FONTE = "Small Fonts"


def formatar_data_hora(data_hora):
    try:
        dt = datetime.strptime(data_hora, "%Y-%m-%d %H:%M:%S")
        return dt.strftime("%d/%m/%Y %H:%M")
    except ValueError:
        return data_hora

class TelaForum(ctk.CTkFrame):
    def __init__(self, master, usuario, organizacao, ao_voltar):
        super().__init__(master)
        self.usuario = usuario
        self.organizacao = organizacao
        self.ao_voltar = ao_voltar
        self.controller = MensagemController()
        self.editando_mensagem_id = None

        topo = ctk.CTkFrame(self, fg_color="transparent")
        topo.pack(fill="x", padx=20, pady=(15, 5))
        ctk.CTkButton(topo, text="Voltar", width=80, font=(FONTE, 16), command=self.ao_voltar).pack(side="left")
        ctk.CTkLabel(topo, text="Fórum da Organização", font=(FONTE, 22, "bold")).pack(side="left", padx=15)

        escrita = ctk.CTkFrame(self, fg_color="transparent")
        escrita.pack(fill="x", padx=20, pady=10)
        self.entrada = ctk.CTkEntry(escrita, placeholder_text="Escreva sua mensagem aqui...", font=(FONTE, 16), height=38)
        self.entrada.pack(side="left", fill="x", expand=True)
        self.entrada.bind("<Return>", lambda event: self.enviar())
        self.botao_enviar = ctk.CTkButton(escrita, text="Publicar", width=110, height=38, font=(FONTE, 16), command=self.enviar)
        self.botao_enviar.pack(side="left", padx=(10, 0))

        self.label_msg = ctk.CTkLabel(self, text="", font=(FONTE, 13))
        self.label_msg.pack(pady=(0, 5))

        self.lista = ctk.CTkScrollableFrame(self)
        self.lista.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        self.carregar_mensagens()

    def carregar_mensagens(self):
        for widget in self.lista.winfo_children():
            widget.destroy()

        mensagens = self.controller.listar_por_organizacao(self.organizacao['id'])
        if not mensagens:
            ctk.CTkLabel(self.lista, text="Nenhuma mensagem ainda.", font=(FONTE, 16)).pack(pady=20)
            return

        gestor_dono = self.organizacao['gestor_id'] == self.usuario['id']   

        for mensagem in mensagens:
            frame = ctk.CTkFrame(self.lista)
            frame.pack(fill="x", pady=6, padx=4)

            cabecalho = ctk.CTkFrame(frame, fg_color="transparent")
            cabecalho.pack(fill="x", padx=12, pady=(8, 0))
            ctk.CTkLabel(cabecalho, text=mensagem['autor'], font=(FONTE, 16, "bold")).pack(side="left")
            ctk.CTkLabel(cabecalho, text=f" | {formatar_data_hora(mensagem['data_hora'])}", font=(FONTE, 12), text_color="gray").pack(side="left")

            ctk.CTkLabel(frame, text=mensagem['texto'], font=(FONTE, 16), wraplength=650, justify="left", anchor="w").pack(fill="x", padx=12, pady=(4, 8))

            autor = mensagem['usuario_id'] == self.usuario['id']
            if autor or gestor_dono:
                botoes = ctk.CTkFrame(frame, fg_color="transparent")
                botoes.pack(anchor="e", padx=12, pady=(0, 8))

                if autor:
                    ctk.CTkButton(botoes, text="Editar", width=70, font=(FONTE, 12), command=lambda m=mensagem: self.iniciar_edicao(m)).pack(side="left", padx=4)

                ctk.CTkButton(botoes, text="Excluir", width=70, font=(FONTE, 12), fg_color="#B33A3A", command=lambda m=mensagem: self.excluir(m)).pack(side="left", padx=4)

    def enviar(self):
        texto = self.entrada.get()

        if self.editando_mensagem_id is None:
            sucesso, mensagem = self.controller.publicar(self.organizacao['id'], self.usuario['id'], texto)
        else:
            sucesso, mensagem = self.controller.editar(self.editando_mensagem_id, self.usuario['id'], texto)

        if sucesso:
            self.entrada.delete(0, "end")
            self.editando_mensagem_id = None
            self.botao_enviar.configure(text="Publicar")
            self.label_msg.configure(text=mensagem, text_color="green")
            self.carregar_mensagens()
        else:
            self.label_msg.configure(text=mensagem, text_color="red")

    def iniciar_edicao(self, mensagem):
        self.editando_mensagem_id = mensagem['id']
        self.entrada.delete(0, "end")
        self.entrada.insert(0, mensagem['texto'])
        self.entrada.focus()
        self.botao_enviar.configure(text="Salvar")
        self.label_msg.configure(text="Editando mensagem...", text_color="gray")

    def excluir(self, mensagem):
        confirma = messagebox.askyesno("Excluir mensagem", "Deseja excluir esta mensagem?")
        if not confirma:
            return
        sucesso, mensagem = self.controller.excluir(mensagem['id'], self.usuario['id'])
        if sucesso:
            self.label_msg.configure(text=mensagem, text_color="green")
        else:
            self.label_msg.configure(text=mensagem, text_color="red")
        self.carregar_mensagens()
            