#!/bin/bash

# Script para executar o AppCouti no ambiente virtual
# Autor: Configuração automática para Ubuntu Linux

echo "=== AppCouti - Sistema de Cadastro de Documentos ==="
echo "Iniciando aplicação..."

VENV_DIR="venv"
if [ -d ".venv" ]; then
    VENV_DIR=".venv"
fi

# Verificar se o ambiente virtual existe
if [ ! -d "$VENV_DIR" ]; then
    echo "❌ Ambiente virtual não encontrado!"
    echo "Execute primeiro: python3 -m venv .venv  # ou venv"
    echo "Depois: source $VENV_DIR/bin/activate && pip install -r requirements.txt"
    exit 1
fi

# Ativar ambiente virtual
echo "🔧 Ativando ambiente virtual... ($VENV_DIR)"
source "$VENV_DIR/bin/activate"

# Verificar se as dependências estão instaladas
echo "🔍 Verificando dependências..."
python3 -c "import tkinter, PIL, pandas, cryptography, tkcalendar, pyperclip" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "❌ Dependências não encontradas!"
    echo "Execute: pip install -r requirements.txt"
    exit 1
fi

echo "✅ Ambiente configurado com sucesso!"
echo "🚀 Iniciando aplicação..."

# Executar a aplicação usando o python do venv
"$VENV_DIR/bin/python" telaLogin.py

echo "👋 Aplicação encerrada."
