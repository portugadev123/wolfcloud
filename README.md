# WolfCloud

Plataforma gratuita para hospedagem e gerenciamento de bots Discord.

## Recursos

- Cadastro e autenticação de usuários
- Painel administrativo
- Gerenciamento de bots por usuário
- Banco SQLite e configuração por variáveis de ambiente
- Interface responsiva em HTML, CSS e JavaScript

## Executar localmente

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python backend.py
```

Acesse `http://localhost:5000`.
