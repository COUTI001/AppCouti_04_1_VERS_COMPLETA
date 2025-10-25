# AppCouti - Sistema de Cadastro de Documentos

Sistema de gerenciamento de documentos com interface gráfica desenvolvido em Python com Tkinter.

## 📋 Pré-requisitos

- **Ubuntu Linux** (ou distribuição baseada em Debian)
- **Python 3.8+** (recomendado Python 3.13+)
- **pip3** (gerenciador de pacotes Python)

## 🚀 Instalação Rápida
# AppCouti - Sistema de Cadastro de Documentos

Sistema de gerenciamento de documentos com interface gráfica desenvolvido em Python (Tkinter).

## 📋 Pré-requisitos

- Ubuntu / Debian-like (ou qualquer sistema com Python 3)
- Python 3.8+ (recomendado 3.13+)
- pip

Observação: o projeto usa um ambiente virtual. Recomendado criar o venv em `.venv` (o `run.sh` e as configurações do workspace procuram por `.venv` primeiro).

## 🚀 Setup rápido (recomendado)

1. Criar o ambiente virtual (na raiz do repositório):

```bash
python3 -m venv .venv
```

2. Ativar o ambiente virtual:

```bash
source .venv/bin/activate
```

3. Atualizar pip e instalar dependências:

```bash
.venv/bin/python -m pip install --upgrade pip
.venv/bin/pip install -r requirements.txt
```

4. Executar a aplicação (opção recomendada):

```bash
./run.sh
```

Ou executar diretamente com o Python do venv:

```bash
.venv/bin/python telaLogin.py
```

## 🧰 VS Code (opcional)

- Já existe `.vscode/settings.json` no projeto que aponta para `${workspaceFolder}/.venv/bin/python`. Ao abrir o projeto no VS Code, selecione o interpretador `Python: Select Interpreter` apontando para `.venv/bin/python` caso não seja escolhido automaticamente.
- Se usar a extensão Code Runner, o workspace foi configurado para usar o python do venv ou system `python3` como fallback.

## 📦 Dependências principais

- Pillow (imagens)
- pandas (manipulação de dados)
- cryptography (Fernet)
- tkcalendar (widgets de calendário)
- pyperclip (copiar/colar)
- odfpy / openpyxl (leitura/escrita de planilhas)

Todas estão listadas em `requirements.txt`.

## 🐞 Problemas comuns e soluções

- Erro: "/bin/sh: 1: python: not found"
	- Causa: algum processo/executor tentou chamar `python` (não presente). Solução: use o Python do venv ou instale o pacote `python-is-python3` no sistema se realmente quiser o comando `python`:

```bash
sudo apt update
sudo apt install python-is-python3
```

- Erro: "tkinter não encontrado"
	- Instalar o pacote do sistema:

```bash
sudo apt update
sudo apt install python3-tk
```

- Erro ao instalar/compilar Pillow (dependências de sistema)
	- Exemplo de pacotes úteis em Debian/Ubuntu:

```bash
sudo apt install build-essential libjpeg-dev zlib1g-dev libtiff5-dev libfreetype6-dev liblcms2-dev tk-dev
```

- Erro: módulo não encontrado (ex.: cryptography)
	- Garanta que o venv está ativo e que você instalou `requirements.txt` com o pip do venv:

```bash
source .venv/bin/activate
pip install -r requirements.txt
```

## 🖥️ Observações sobre GUI

- Se estiver executando via SSH sem DISPLAY, a interface gráfica (Tkinter) não abrirá. Execute localmente em um desktop ou use X forwarding com cuidado.
- O app exibe avisos quando não consegue usar `.ico` em Linux e passa a usar PNG automaticamente — é apenas um aviso.

## � Estrutura do projeto (resumo)

```
AppCouti_04_1_VERS_COMPLETA/
├── telaLogin.py        # Entrada principal da aplicação
├── Application.py      # Módulo auxiliar
├── requirements.txt    # Dependências do projeto
├── install.sh          # Script de instalação (opcional)
├── run.sh              # Script de execução (detecta .venv ou venv)
├── .venv/              # (recomendado) ambiente virtual do projeto
└── assets/             # imagens, ícones, planilhas (ODS/XLSX)
```

## ✅ Comandos úteis

```bash
# criar e ativar venv
python3 -m venv .venv
source .venv/bin/activate

# instalar dependências
.venv/bin/pip install -r requirements.txt

# executar
./run.sh
```

## 📞 Suporte

Se encontrar problemas, cole aqui a saída do terminal (mensagens de erro completas) e eu ajudo a resolver.

---

Desenvolvido para Ubuntu/Debian com Python 3.13+ (também funcionará em outras distribuições com pequenas adaptações)
