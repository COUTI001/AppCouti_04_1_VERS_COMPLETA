# Notas Específicas para Linux

Este documento contém informações importantes sobre a execução do AppCouti no Ubuntu/Linux.

## 🐧 Diferenças entre Windows e Linux

### 1. Ícones da Aplicação

**Problema Original:**
- No Windows, o Tkinter suporta arquivos `.ico` nativamente
- No Linux, o Tkinter **não suporta** arquivos `.ico` através do método `iconbitmap()`

**Solução Implementada:**
- O código agora detecta automaticamente o sistema operacional
- Se `iconbitmap()` falhar (Linux), usa `iconphoto()` com arquivos PNG
- Você verá uma mensagem de aviso, mas o aplicativo funciona normalmente

```
Aviso: iconbitmap não suportado neste sistema. Tentando alternativa...
Ícone configurado usando PNG: /caminho/para/Log_Couti_01.png
```

### 2. Arquivos Modificados

Os seguintes arquivos foram adaptados para Linux:

1. **telaLogin.py** - Função `set_icon()` com fallback para PNG
2. **Application.py** - Função `set_icon()` com fallback para PNG

### 3. Dependências do Sistema

Além das dependências Python, certifique-se de ter instalado:

```bash
# Tkinter (interface gráfica)
sudo apt install python3-tk

# Bibliotecas para imagens (opcional, mas recomendado)
sudo apt install python3-pil python3-pil.imagetk

# Ferramentas de desenvolvimento Python
sudo apt install python3-dev python3-venv
```

## 🔧 Execução no Linux

### Opção 1: Script Automático (Recomendado)
```bash
./run.sh
```

### Opção 2: Manual
```bash
source venv/bin/activate
python3 telaLogin.py
```

### Opção 3: Sem Ambiente Virtual (NÃO RECOMENDADO)
```bash
python3 telaLogin.py
# Isso só funciona se todas as dependências estiverem instaladas globalmente
```

## ⚠️ Avisos Comuns e Seguros

Estes avisos são normais e não afetam o funcionamento:

1. **"Aviso: iconbitmap não suportado neste sistema"**
   - Normal no Linux
   - O ícone será carregado usando PNG automaticamente

2. **"Ícone não encontrado"**
   - Se os arquivos PNG não existirem
   - O aplicativo funciona sem ícone na barra de título

## 🎨 Formato de Ícones

### Windows
- Formato: `.ico`
- Método: `iconbitmap()`
- Arquivo: `Mod_Log_02.ico`

### Linux
- Formato: `.png`
- Método: `iconphoto()`
- Arquivo: `Log_Couti_01.png` (fallback)

## 🚀 Performance

O aplicativo deve ter performance similar no Linux e Windows. Se notar lentidão:

1. Verifique se está usando o ambiente virtual
2. Certifique-se de que não há processos pesados rodando
3. Monitore o uso de memória:
   ```bash
   top -p $(pgrep -f telaLogin.py)
   ```

## 🔐 Arquivos de Dados

Os arquivos de dados são totalmente compatíveis entre Windows e Linux:
- `administrador.ods` - Credenciais do administrador
- `militares.ods` - Credenciais dos militares
- `planilhaDocumentos.ods` - Documentos cadastrados
- `chave.key` - Chave de criptografia
- `numero_sequencial.txt` - Contador de documentos

**Importante**: Esses arquivos podem ser copiados entre sistemas operacionais sem problemas.

## 🐛 Depuração

Para ver mensagens de debug detalhadas:

```bash
source venv/bin/activate
python3 telaLogin.py 2>&1 | tee app_debug.log
```

Isso salvará todas as mensagens em `app_debug.log` para análise.

## 📊 Checklist de Funcionamento

- [ ] Ambiente virtual criado (`venv/` existe)
- [ ] Dependências instaladas (sem erros ao importar)
- [ ] Arquivos PNG existem no diretório
- [ ] Arquivos ODS são acessíveis
- [ ] Interface gráfica abre sem erros
- [ ] Login funciona corretamente
- [ ] Cadastro de documentos funciona
- [ ] Salvamento funciona

## 💡 Dicas Adicionais

1. **Permissões de Arquivos**: Certifique-se de que os arquivos têm permissões adequadas
   ```bash
   chmod 644 *.ods *.png
   chmod 755 *.sh
   ```

2. **Variáveis de Ambiente**: Para melhor compatibilidade com displays:
   ```bash
   export DISPLAY=:0
   ./run.sh
   ```

3. **Execução em Servidor sem GUI**: Não é possível executar diretamente em servidor sem X11. Use:
   - VNC
   - X11 forwarding via SSH: `ssh -X user@host`
   - Xvfb (virtual framebuffer)

## 🔄 Migrando do Windows para Linux

Se você desenvolveu no Windows e está migrando para Linux:

1. Copie todos os arquivos para o Linux
2. Execute `./install.sh` para criar novo ambiente virtual
3. Os arquivos de dados (`.ods`) funcionam sem modificações
4. O código agora é multiplataforma e funcionará automaticamente

---

**Nota**: Todas as correções foram implementadas para garantir compatibilidade total com Linux, mantendo a compatibilidade com Windows.
