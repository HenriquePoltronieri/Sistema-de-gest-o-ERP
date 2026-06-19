# ERP Restaurante

Sistema de gestão para pequenos restaurantes e lanchonetes. Backend em **Flask** com banco de dados via **SQLAlchemy** e frontend integrado com templates **Jinja2**, CSS customizado e JavaScript puro.

---

## Acesso ao Sistema

> Após rodar o projeto, acesse: **http://localhost:5000**

### Login padrão

| Campo  | Valor             |
|--------|-------------------|
| E-mail | admin@erp.com     |
| Senha  | 123456            |

> Caso queira criar uma nova conta, acesse **/register** antes de fazer login.

---

## Funcionalidades

- **Dashboard** — faturamento total, número de vendas, alertas de estoque baixo e produtos mais vendidos
- **Produtos** — cadastro, edição e exclusão com controle de estoque
- **Clientes** — cadastro completo com nome, telefone e e-mail
- **Vendas** — registro de vendas com múltiplos itens, desconto automático do estoque e cálculo do total
- **Autenticação** — login com JWT, rotas protegidas, logout

---

## Tecnologias

| Camada    | Tecnologia                          |
|-----------|-------------------------------------|
| Backend   | Python 3.12 + Flask 3               |
| Banco     | SQLite (dev) / MySQL (prod)         |
| ORM       | SQLAlchemy 2                        |
| Auth      | JWT via `python-jose` + `bcrypt`    |
| Frontend  | Jinja2 + Bootstrap 5 + JS puro      |

---

## Estrutura do Projeto

```
Sistema-de-gest-o-ERP/
├── backend/
│   ├── __init__.py          # App factory Flask
│   ├── database.py          # Conexão SQLAlchemy
│   ├── models/              # User, Product, Customer, Sale
│   ├── routes/              # Blueprints: auth, products, customers, sales, dashboard, views
│   ├── services/            # Lógica de negócio
│   ├── utils/
│   │   ├── auth.py          # JWT e bcrypt
│   │   └── errors.py        # AppError customizado
│   ├── templates/           # HTML (login, dashboard, produtos, clientes, vendas)
│   └── static/
│       ├── css/style.css
│       └── js/app.js
├── run.py                   # Ponto de entrada
├── requirements.txt
└── .env                     # Variáveis de ambiente (não versionar)
```

---

## Como Rodar

### 1. Clone e instale as dependências

```bash
pip install -r requirements.txt
```

### 2. Configure o `.env`

```env
DATABASE_URL=sqlite:///erp.db
SECRET_KEY=sua-chave-secreta
```

Para MySQL, substitua a `DATABASE_URL`:

```env
DATABASE_URL=mysql+pymysql://usuario:senha@localhost/nome_do_banco
```

### 3. Inicie o servidor

```bash
python run.py
```

Acesse: [http://localhost:5000](http://localhost:5000)

---

## API REST

Todas as rotas abaixo exigem o header `Authorization: Bearer <token>` (exceto auth).

| Método | Rota                      | Descrição                  |
|--------|---------------------------|----------------------------|
| POST   | /api/auth/register        | Cadastrar usuário          |
| POST   | /api/auth/login           | Login — retorna token JWT  |
| GET    | /api/products/            | Listar produtos            |
| POST   | /api/products/            | Criar produto              |
| PUT    | /api/products/\<id\>      | Atualizar produto          |
| DELETE | /api/products/\<id\>      | Excluir produto            |
| GET    | /api/customers/           | Listar clientes            |
| POST   | /api/customers/           | Criar cliente              |
| PUT    | /api/customers/\<id\>     | Atualizar cliente          |
| DELETE | /api/customers/\<id\>     | Excluir cliente            |
| GET    | /api/sales/               | Listar vendas              |
| POST   | /api/sales/               | Registrar venda            |
| GET    | /api/dashboard/revenue    | Faturamento total          |
| GET    | /api/dashboard/low-stock  | Produtos com estoque baixo |
| GET    | /api/dashboard/top-products | Produtos mais vendidos   |
