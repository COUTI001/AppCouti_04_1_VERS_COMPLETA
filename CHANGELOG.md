# Histórico de Alterações - AppCouti

## [1.1.0] - 2024-10-24

### 🐧 Compatibilidade com Linux
- **Corrigido**: Erro `_tkinter.TclError: bitmap not defined` no Ubuntu/Linux
- **Adicionado**: Suporte automático para ícones PNG quando `.ico` não é suportado
- **Modificado**: Função `set_icon()` em `telaLogin.py` e `Application.py`

### 📦 Gerenciamento de Dependências
- **Criado**: `requirements.txt` com todas as dependências necessárias
- **Criado**: Ambiente virtual Python (`venv/`)
- **Instalado**: Todas as dependências no ambiente virtual

### 🚀 Scripts de Automação
- **Criado**: `install.sh` - Script de instalação automática
- **Criado**: `run.sh` - Script para executar a aplicação
- **Criado**: `test_env.sh` - Script de teste do ambiente

### 📚 Documentação
- **Criado**: `README.md` - Guia completo de instalação e uso
- **Criado**: `LINUX_NOTES.md` - Notas específicas para Linux
- **Criado**: `CHANGELOG.md` - Este arquivo

### 🔧 Melhorias Técnicas

#### telaLogin.py
```python
# ANTES (não funcionava no Linux)
def set_icon(self, icon_filename):
    self.root.iconbitmap(icon_path)

# DEPOIS (funciona em Windows e Linux)
def set_icon(self, icon_filename):
    try:
        self.root.iconbitmap(icon_path)  # Windows
    except Exception:
        # Fallback para Linux usando PNG
        icon_image = Image.open(png_icon)
        icon_photo = ImageTk.PhotoImage(icon_image)
        self.root.iconphoto(True, icon_photo)
```

#### Application.py
- Mesma correção aplicada à função `set_icon()`

### 🐛 Bugs Corrigidos
1. **Erro de ícone no Linux**: Aplicação travava ao tentar carregar `.ico`
2. **Dependências ausentes**: Agora todas são instaladas automaticamente
3. **Falta de documentação**: README completo adicionado

### ⚡ Performance
- Sem impacto na performance
- Tempo de inicialização similar em ambos os sistemas

### 🔒 Segurança
- Nenhuma alteração no sistema de criptografia
- Compatibilidade mantida com arquivos existentes

### 📋 Compatibilidade

#### Sistemas Operacionais
- ✅ Ubuntu Linux 20.04+
- ✅ Debian 10+
- ✅ Windows 10/11 (compatibilidade mantida)
- ⚠️  macOS (não testado, mas deve funcionar)

#### Versões Python
- ✅ Python 3.8
- ✅ Python 3.9
- ✅ Python 3.10
- ✅ Python 3.11
- ✅ Python 3.12
- ✅ Python 3.13 (testado)

### 🎯 Próximas Melhorias Planejadas
- [ ] Tema escuro opcional
- [ ] Exportação para PDF
- [ ] Backup automático
- [ ] Interface multilíngue

---

## [1.0.0] - Data anterior

### Funcionalidades Iniciais
- Sistema de login com criptografia
- Cadastro de documentos
- Gerenciamento de usuários
- Interface gráfica com Tkinter
- Suporte a planilhas ODS
