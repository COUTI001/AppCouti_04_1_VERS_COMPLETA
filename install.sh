#!/bin/bash

# Script de instalação para o AppCouti
# Autor: Configuração automática para Ubuntu Linux

echo "=== AppCouti - Instalação do Sistema ==="
echo "Configurando ambiente para Ubuntu Linux..."

# Verificar se Python 3 está instalado
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 não encontrado!"
    echo "Instale Python 3 com: sudo apt update && sudo apt install python3 python3-pip python3-venv"
    exit 1
fi

echo "✅ Python 3 encontrado: $(python3 --version)"

# Verificar se pip está instalado
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 não encontrado!"
    echo "Instale pip3 com: sudo apt install python3-pip"
    exit 1
fi

echo "✅ pip3 encontrado"

# Criar ambiente virtual se não existir
if [ ! -d "venv" ]; then
    echo "🔧 Criando ambiente virtual..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "❌ Erro ao criar ambiente virtual!"
        exit 1
    fi
    echo "✅ Ambiente virtual criado com sucesso!"
else
    echo "✅ Ambiente virtual já existe"
fi

# Ativar ambiente virtual
echo "🔧 Ativando ambiente virtual..."
source venv/bin/activate

# Atualizar pip
echo "🔧 Atualizando pip..."
pip install --upgrade pip

# Instalar dependências
echo "📦 Instalando dependências..."
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Erro ao instalar dependências!"
    exit 1
fi

echo "✅ Dependências instaladas com sucesso!"

# Verificar instalação
echo "🔍 Verificando instalação..."
python3 -c "import tkinter, PIL, pandas, cryptography, tkcalendar, pyperclip; print('✅ Todas as dependências foram instaladas corretamente!')"

if [ $? -eq 0 ]; then
    echo ""
    echo "🎉 Instalação concluída com sucesso!"
    echo ""
    echo "Para executar a aplicação, use:"
    echo "  ./run.sh"
    echo ""
    echo "Ou manualmente:"
    echo "  source venv/bin/activate"
    echo "  python3 telaLogin.py"
    echo ""
else
    echo "❌ Erro na verificação das dependências!"
    exit 1
fi
