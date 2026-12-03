# 🧭 Trilha

Trilha é um sistema desktop de gestão de organizações estudantis (como ligas acadêmicas, diretórios acadêmicos, atléticas e grupos de estudos), desenvolvido como projeto interdisciplinar do 1º período do curso de Sistemas de Informação da Universidade Federal Rural de Pernambuco (UFRPE).

Hoje, essa gestão costuma ser manual e fragmentada, espalhada entre Discord, grupos de WhatsApp e planilhas. A proposta do Trilha é centralizar atividades, materiais e participação em um único lugar

## 🎯 Público-alvo

Gestores e membros de organizações estudantis em ambiente universitário.

## 🛠️ Funcionalidades 

🔐 Cadastro e login de usuários (gestor e membro)

🔑 Níveis de acesso diferentes para gestores e membros

🏛️ Lista e busca de organizações cadastradas

📅 Calendário de atividades da organização: cadastro, edição e exclusão pelo gestor

📝 Inscrição e cancelamento de inscrição em atividades

✅ Controle de presença dos inscritos pelo gestor

👤 Minha conta: alteração dos dados e exclusão da conta

📄 Certificado em PDF ao atingir critério de presença mínima

💬 Fórum por organização

## 💡 Funcionalidades de inovação

Em vez de o gestor conferir planilhas de presença, o Trilha liga as etapas em um fluxo único: o membro se inscreve na atividade, gestor registra a presença em atividades e no fim o membro recebe o certificado pela participação nas atividades.

## 🛠️ Tecnologias

Python

CustomTkinter

Pillow

SQLite

ReportLab

## 🧩 Organização dos módulos

O projeto segue uma divisão em camadas. Cada módulo tem uma responsabilidade:

Tela -> Controller -> Repository -> Banco SQLite

## 🚀 Como executar

Clone o repositório:  
```bash
git clone https://github.com/felipecorreiaa/trilha.git
cd trilha
```

Instale as dependências:  
```bash
pip install -r requirements.txt
```

Execute o sistema:  
```bash
python main_gui.py
```

## 🚀 Release 1.0
|Funcionalidade	| Descrição |
|---|---|
| Menu Inicial | Menu principal do sistema. Se o usuário digitar uma opção inexistente, é notificado e solicitado a digitar novamente. |
| Cadastro de Conta |	Cadastro de usuário (gestor ou membro) com e-mail, senha e tipo de cadastro. |
| Organizações (Membro) |	O membro visualiza as organizações cadastradas. |
| Organizações (Gestor) |	O gestor visualiza, cadastra, edita e exclui organizações, com validação de nome inválido e de nome já existente. |
| Busca de organização por palavra-chave |	O usuário visualiza as organizações cadastradas e pode fazer uma busca usando apenas palavras para encontrar a organização desejada. |

## 🚀 Release 2.0

| Funcionalidade | Descrição |
|---|---|
| Cadastro de Atividade | O gestor adiciona uma atividade à agenda da organização (nome, dia, horário, descrição e link de inscrição opcional), exibida para todos os usuários. Valida campos em branco, dia, horário e se o usuário é o gestor da organização. |
| Leitura e Edição de Atividade | Qualquer usuário vê as atividades da organização, ordenadas por data e horário. O gestor edita uma atividade, mantendo os valores atuais dos campos deixados em branco. |
| Exclusão de Atividade | O gestor exclui uma atividade (e as inscrições ligadas a ela) após confirmar a exclusão. |
| Inscrição na Atividade | O usuário se inscreve em uma atividade da organização ou cancela a inscrição. Não permite inscrição em atividade que já aconteceu nem inscrição duplicada. |
| Controle de Presença | O gestor escolhe uma atividade, vê os inscritos e marca ou desmarca a presença de cada um. |


## 🚀 Release 3.0

| Funcionalidade | Descrição |
|---|---|
| Emissão de Certificado em PDF | Ao atingir critério mínimo de presença, o membro consegue emitir um certificado de participação. |
| Publicação de Mensagem no Fórum | Qualquer usuário pode publicar uma mensagem no fórum de uma organização com limite de 280 caracteres. |
| Leitura do Fórum | Qualquer usuário pode ver as mensagens do fórum da organização. |
| Edição de Mensagem | O autor pode editar o texto da própria mensagem. |
| Exclusão de Mensagem | O autor pode excluir a própria mensagem, e o gestor da organização pode excluir qualquer mensagem do fórum, após confirmar. |

## 📚 Conteúdos da ementa na Release 3.0

| Funcionalidade | Conteúdo da ementa | Como aparece no código |
|---|---|---|
| Certificado em PDF | Funções; expressões; estrutura de controle | A função `criar_pdf` recebe os dados do membro (nome, organização, presenças, data), cria o PDF com o ReportLab e devolve o caminho do arquivo. Posições do texto calculadas com expressões (`largura / 2`). O certificado só é emitido se o membro atingiu a presença mínima (`if`). |Posições calculadas com expressões (`largura - 50`). |
| Publicação de mensagem | Orientação a objetos; estrutura de controle; estruturas de dados | Classes `MensagemController` e `MensagemRepository`. Validações com `if`. Tuplas nos parâmetros do SQL e no retorno `(sucesso, mensagem)`. |
| Leitura do fórum | Estruturas de dados; repetição; funções | `fetchall()` devolve uma lista de registros acessados por nome (`postagem['autor']`). `for` cria um frame por mensagem, e `formatar_data_hora` formata a data. |
| Edição de mensagem | Orientação a objetos; estrutura de controle | Atributo `editando_mensagem_id` guarda o estado da tela. Só o autor pode edita. |
| Exclusão de mensagem | Estrutura de controle; operadores | Permissão com operadores lógicos (`autor`, `gestor`). Autor ou gestor da organização pode excluir. |

## 🖼️ Telas

### Login e Tela de organizações
<img src="prints/inicio.png" width="350"> <img src="prints/organizações.png" width="350">

### Fórum e Tela da organização
<img src="prints/fórum.png" width="300"> <img src="prints/organização.png" width="300">

### Minha conta e Tela de minhas organizações (gestor)
<img src="prints/conta.png" width="300"> <img src="prints/minhas-organizações.png" width="300">

## Possibilidade de Futuras Funcionalidades

📁 Repositório de arquivos da organização (upload e download)

📧 Confirmação de cadastro por e-mail


## 🎓 Projeto acadêmico

Projeto em desenvolvimento durante o 1º período do curso de Sistemas de Informação da Universidade Federal Rural de Pernambuco (UFRPE) pelo estudante Felipe Albuquerque Correia.
