#!/bin/bash

# Script para executar o AppCouti no ambiente virtual
# Autor: Configuração automática para Ubuntu Linux

echo "=== AppCouti - Sistema de Cadastro de Documentos ==="
echo "Iniciando aplicação..."

# Verificar se o ambiente virtual existe
if [ ! -d "venv" ]; then
    echo "❌ Ambiente virtual não encontrado!"
    echo "Execute primeiro: python3 -m venv venv"
    echo "Depois: source venv/bin/activate && pip install -r requirements.txt"
    exit 1
fi

# Ativar ambiente virtual
echo "🔧 Ativando ambiente virtual..."
source venv/bin/activate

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

# Executar a aplicação
python3 telaLogin.py

echo "👋 Aplicação encerrada."
