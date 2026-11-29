# Comunidade

Site de comunidade desenvolvido com **Flask**, onde usuários podem criar uma conta, fazer login, editar o perfil e publicar posts.

## Funcionalidades

- Cadastro de usuários (criar conta)
- Login e logout
- Página de perfil e edição de perfil
- Criação e visualização de posts
- Lista de usuários da comunidade
- Página de contato
- Navbar compartilhada entre as páginas

## Tecnologias

- Python 3
- Flask
- Flask-WTF (formulários) <!-- confirmar -->
- Flask-SQLAlchemy (banco de dados) <!-- confirmar -->
- Flask-Login (autenticação) <!-- confirmar -->
- HTML, CSS e Jinja2

## Estrutura do projeto


```
comunidade-impressionadora/
├── comunidadeimpressionadora/
│   ├── static/            # CSS, imagens e arquivos estáticos
│   ├── templates/         # Páginas HTML (Jinja2)
│   │   ├── base.html
│   │   ├── navbar.html
│   │   ├── home.html
│   │   ├── login.html
│   │   ├── criarconta.html
│   │   ├── perfil.html
│   │   ├── editarperfil.html
│   │   ├── criarpost.html
│   │   ├── post.html
│   │   ├── usuarios.html
│   │   └── contato.html
│   ├── __init__.py        # Criação e configuração do app
│   ├── forms.py           # Formulários
│   ├── models.py          # Modelos do banco de dados
│   └── routes.py          # Rotas da aplicação
├── main.py                # Ponto de entrada
├── requirements.txt       # Dependências
├── LICENÇA
└── README.md
```

## Como rodar o projeto

1. Clone o repositório:
   ```bash
   git clone https://github.com/SEU_USUARIO/NOME_DO_REPOSITORIO.git
   cd NOME_DO_REPOSITORIO
   ```

2. Crie e ative o ambiente virtual:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate      # Windows
   source .venv/bin/activate   # Linux/macOS
   ```

3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure as variáveis de ambiente (crie um arquivo `.env` na raiz): <!-- confirmar -->
   ```
   SECRET_KEY=sua_chave_secreta
   DATABASE_URL=sqlite:///comunidade.db
   ```

5. Inicie a aplicação:
   ```bash
   python main.py
   ```

6. Acesse no navegador: `http://127.0.0.1:5000`

## Páginas

| Rota / Página | Descrição |
|---|---|
| Home | Página inicial com os posts |
| Login | Acesso à conta |
| Criar conta | Cadastro de novo usuário |
| Perfil | Dados do usuário |
| Editar perfil | Atualização dos dados do perfil |
| Criar post | Publicação de um novo post |
| Post | Visualização de um post |
| Usuários | Lista de usuários da comunidade |
| Contato | Formulário/informações de contato |
## Autor 

Willian
https://github.com/WillianMacedo-09

