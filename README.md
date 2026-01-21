# Restaurante-PYTHON

Projeto simples em Python para cadastro de restaurantes, avaliacoes e cardapio.

## Funcionalidades

- Cadastra restaurantes com nome e categoria.
- Altera status (ativo/inativo).
- Recebe avaliacoes de 0 a 5.
- Calcula media das avaliacoes.
- Mostra mensagem quando nao ha avaliacoes.
- Gerencia cardapio com itens (prato, bebida e sobremesa).
- Aplica desconto percentual nos itens do cardapio.

## Estrutura

- `app.py`: exemplo de uso.
- `modelos/restaurante.py`: classe Restaurante.
- `modelos/avaliacao.py`: classe Avaliacao.
- `modelos/cardapio/item_cardapio.py`: classe base do cardapio.
- `modelos/cardapio/prato.py`: item do tipo Prato.
- `modelos/cardapio/bebida.py`: item do tipo Bebida.
- `modelos/cardapio/sobremesa.py`: item do tipo Sobremesa.

## Ambiente virtual e dependencias

Crie e ative o ambiente virtual:

```bash
python -m venv venv
```

Windows (PowerShell):

```powershell
.\venv\Scripts\Activate.ps1
```

Windows (CMD):

```cmd
.\venv\Scripts\activate.bat
```

Instale as dependencias:

```bash
pip install -r requirements.txt
```

## Como executar

```bash
python app.py
```
