#!/bin/bash

# Script de teste do ambiente
# Verifica se tudo está configurado corretamente

echo "=== Teste de Ambiente - AppCouti ==="
echo ""

# Verificar se o ambiente virtual existe
if [ -d "venv" ]; then
    echo "✅ Ambiente virtual encontrado"
else
    echo "❌ Ambiente virtual não encontrado"
    exit 1
fi

# Ativar ambiente virtual
source venv/bin/activate

echo "✅ Ambiente virtual ativado"
echo ""

# Testar imports
echo "🔍 Testando imports das dependências..."
python3 << 'EOF'
import sys
try:
    import tkinter
    print("✅ tkinter - OK")
except ImportError as e:
    print(f"❌ tkinter - ERRO: {e}")
    sys.exit(1)

try:
    from PIL import Image, ImageTk
    print("✅ PIL/Pillow - OK")
except ImportError as e:
    print(f"❌ PIL/Pillow - ERRO: {e}")
    sys.exit(1)

try:
    import pandas
    print("✅ pandas - OK")
except ImportError as e:
    print(f"❌ pandas - ERRO: {e}")
    sys.exit(1)

try:
    from cryptography.fernet import Fernet
    print("✅ cryptography - OK")
except ImportError as e:
    print(f"❌ cryptography - ERRO: {e}")
    sys.exit(1)

try:
    from tkcalendar import DateEntry
    print("✅ tkcalendar - OK")
except ImportError as e:
    print(f"❌ tkcalendar - ERRO: {e}")
    sys.exit(1)

try:
    import pyperclip
    print("✅ pyperclip - OK")
except ImportError as e:
    print(f"❌ pyperclip - ERRO: {e}")
    sys.exit(1)

print("\n🎉 Todas as dependências estão instaladas corretamente!")
EOF

if [ $? -eq 0 ]; then
    echo ""
    echo "🔍 Testando arquivos do projeto..."
    
    # Verificar arquivos Python
    if [ -f "telaLogin.py" ]; then
        echo "✅ telaLogin.py encontrado"
    else
        echo "❌ telaLogin.py não encontrado"
    fi
    
    if [ -f "Application.py" ]; then
        echo "✅ Application.py encontrado"
    else
        echo "❌ Application.py não encontrado"
    fi
    
    # Verificar imagens
    if [ -f "Log_Couti_01.png" ]; then
        echo "✅ Log_Couti_01.png encontrado"
    else
        echo "⚠️  Log_Couti_01.png não encontrado (ícone pode não aparecer)"
    fi
    
    if [ -f "Log_CPesFN_01.png" ]; then
        echo "✅ Log_CPesFN_01.png encontrado"
    else
        echo "⚠️  Log_CPesFN_01.png não encontrado (imagem pode não aparecer)"
    fi
    
    echo ""
    echo "✅ Ambiente está pronto para uso!"
    echo ""
    echo "Para executar a aplicação:"
    echo "  ./run.sh"
    echo ""
else
    echo ""
    echo "❌ Há problemas com as dependências!"
    echo "Execute: ./install.sh"
fi
