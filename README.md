# AppCouti - Sistema de Cadastro de Documentos

Sistema de gerenciamento de documentos com interface gráfica desenvolvido em Python com Tkinter.

## 📋 Pré-requisitos

- **Ubuntu Linux** (ou distribuição baseada em Debian)
- **Python 3.8+** (recomendado Python 3.13+)
- **pip3** (gerenciador de pacotes Python)

## 🚀 Instalação Rápida

### Opção 1: Instalação Automática
```bash
# Execute o script de instalação
./install.sh
```

### Opção 2: Instalação Manual
```bash
# 1. Criar ambiente virtual
python3 -m venv venv

# 2. Ativar ambiente virtual
source venv/bin/activate

# 3. Instalar dependências
pip install -r requirements.txt
```

## 🎯 Execução

### Opção 1: Script Automático
```bash
./run.sh
```

### Opção 2: Execução Manual
```bash
# Ativar ambiente virtual
source venv/bin/activate

# Executar aplicação
python3 telaLogin.py
```

## 📦 Dependências

O projeto utiliza as seguintes bibliotecas Python:

- **Pillow** - Manipulação de imagens
- **pandas** - Manipulação de dados e planilhas
- **cryptography** - Criptografia de senhas
- **tkcalendar** - Widget de calendário para Tkinter
- **pyperclip** - Funcionalidade de copiar/colar
- **odfpy** - Suporte para arquivos ODS (OpenDocument)

## 🔧 Estrutura do Projeto

```
AppCouti_04_1_VERS_COMPLETA/
├── telaLogin.py          # Arquivo principal da aplicação
├── Application.py        # Módulo da aplicação principal
├── requirements.txt      # Dependências do projeto
├── install.sh           # Script de instalação
├── run.sh              # Script de execução
├── venv/               # Ambiente virtual Python
├── *.ods               # Arquivos de dados (planilhas)
├── *.png               # Imagens do sistema
└── *.ico               # Ícones da aplicação
```

## 🖥️ Funcionalidades

- **Sistema de Login** com criptografia de senhas
- **Cadastro de Usuários** (administradores e militares)
- **Gerenciamento de Documentos** com interface gráfica
- **Importação/Exportação** de planilhas ODS
- **Sistema de Controle** de documentos com numeração sequencial
- **Interface Intuitiva** com Tkinter

## 🔒 Segurança

- Senhas criptografadas usando **Fernet** (cryptography)
- Chaves de criptografia geradas automaticamente
- Dados armazenados em arquivos ODS locais

## 🐛 Solução de Problemas

### Erro: "tkinter não encontrado"
```bash
# Instalar tkinter no Ubuntu
sudo apt update
sudo apt install python3-tk
```

### Erro: "PIL não encontrado"
```bash
# Reinstalar Pillow
source venv/bin/activate
pip install --upgrade Pillow
```

### Erro: "pandas não consegue ler ODS"
```bash
# Instalar dependências para ODS
source venv/bin/activate
pip install odfpy openpyxl
```

### Erro: "bitmap not defined" ou problema com ícone .ico
**Solução**: Este erro foi corrigido! O aplicativo agora detecta automaticamente se está rodando no Linux e usa arquivos PNG como ícone em vez de .ico. Você verá uma mensagem de aviso, mas o aplicativo funcionará normalmente.

## 📝 Notas Importantes

1. **Ambiente Virtual**: Sempre use o ambiente virtual para evitar conflitos de dependências
2. **Arquivos de Dados**: Os arquivos `.ods` são criados automaticamente na primeira execução
3. **Imagens**: Certifique-se de que os arquivos de imagem estão no diretório correto
4. **Permissões**: Os scripts `install.sh` e `run.sh` precisam ter permissão de execução

## 🔄 Atualizações

Para atualizar as dependências:
```bash
source venv/bin/activate
pip install --upgrade -r requirements.txt
```

## 📞 Suporte

Em caso de problemas:
1. Verifique se todas as dependências estão instaladas
2. Confirme que o ambiente virtual está ativo
3. Execute o script de instalação novamente se necessário

---

**Desenvolvido para ambiente Ubuntu Linux com Python 3.13+**
