import os
import sys
import tkinter as tk
from PIL import Image, ImageTk
from tkinter import messagebox
import pandas as pd
from cryptography.fernet import Fernet

from Application import AppBravo


class LoginApp:
    def __init__(self, root):
        self.root = root
        self.FONT_STYLE = ("Time News Roman", 14, "italic")
        self.FONT_STYLE1 = ("Time News Roman", 12, "italic")
        self.FONT_STYLE2 = ("Time News Roman", 10, "italic")
        self.FONT_STYLE3 = ("Time News Roman", 10, "italic")
        self.FONT_COLOR1 = "black"
        self.FONT_COLOR2 = "red"
        self.FONT_COLOR3 = "blue"
        self.root.title("Login de Acesso")
        self.root.resizable(False, False)  # Impede o redimensionamento da janela
        self.largura_janela = 650
        self.altura_janela = 350
        self.carregar_imagem()
        self.inicializar_interface()

        # Inicialização das variáveis
        self.admin_user = None
        self.admin_senha = None
        self.militar = {}

        # Inicialização da chave de criptografia
        self.key = self.carregar_chave()
        self.cipher_suite = Fernet(self.key)

        # Carregamento dos dados
        self.carregar_administrador()
        self.carregar_militares()

        # Inicialização da interface

    #-------------------------------Icone----------------------------
        # Adicionando o ícone à janela
        self.set_icon("Mod_Log_02.ico")  # Substitua "icon.ico" pelo caminho do seu ícone

        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

    #-------------------Carregamento das Imagens---------------------------
    def carregar_imagem(self):
        # Obtendo o caminho das imagens corretamente
        self.img_path = self.resource_path("Log_Couti_01.png")
        self.img_path3 = self.resource_path("Log_CPesFN_01.png")

        try:
            # Carregando a primeira imagem MEU LOGO
            self.image = Image.open(self.img_path)
            new_width, new_height = 140, 60
            if (new_width, new_height) != self.image.size:
                self.image = self.image.resize((new_width, new_height), Image.Resampling.LANCZOS)
            self.image_tk = ImageTk.PhotoImage(self.image)

            # Carregando a quarta imagem CEPESFN
            self.image3 = Image.open(self.img_path3)
            new_width3, new_height3 = 65, 110
            if (new_width3, new_height3) != self.image3.size:
                self.image3 = self.image3.resize((new_width3, new_height3), Image.Resampling.LANCZOS)
            self.image3_tk = ImageTk.PhotoImage(self.image3)

        except Exception as e:
            print(f"Erro ao carregar a imagem: {e}")

    # ------------------- Funções de Criptografia -------------------
    def carregar_chave(self):
        chave_path = "chave.key"
        if not os.path.exists(chave_path):
            chave = Fernet.generate_key()
            with open(chave_path, "wb") as chave_file:
                chave_file.write(chave)
        else:
            with open(chave_path, "rb") as chave_file:
                chave = chave_file.read()
        return chave

    def criptografar_senha(self, senha):
        return self.cipher_suite.encrypt(senha.encode()).decode()

    def descriptografar_senha(self, senha_criptografada):
        try:
            return self.cipher_suite.decrypt(senha_criptografada.encode()).decode()
        except Exception:
            return None

    # ------------------- Funções de Carregamento de Dados -------------------
    def carregar_administrador(self):
        try:
            fsave = 'administrador.ods'
            if os.path.exists(fsave):
                dados = pd.read_excel(fsave, sheet_name="Administrador", engine='odf')
                if not dados.empty:
                    self.admin_user = dados.iloc[0]['Usuario']
                    self.admin_senha = dados.iloc[0]['Senha']
                    print('Admin carregado com sucesso')
                else:
                    print('Nenhum dado encontrado para o administrador.')
            else:
                print(f'O arquivo {fsave} não existe.')
        except Exception as e:
            print(f'Erro ao carregar dados do Admin: {e}')

    def salvar_administrador(self):
        try:
            fsave = 'administrador.ods'
            dados = pd.DataFrame([{'Usuario': self.admin_user, 'Senha': self.admin_senha}])
            with pd.ExcelWriter(fsave, engine='odf') as writer:
                dados.to_excel(writer, sheet_name="Administrador", index=False)
            print('Dados do Admin salvos com sucesso')
        except Exception as e:
            print(f'Erro ao salvar dados do Admin: {e}')

    def carregar_militares(self):
        try:
            fsave = 'militares.ods'
            if os.path.exists(fsave):
                # Lê a planilha com o nome "Militar"
                dados = pd.read_excel(fsave, sheet_name="Militar", engine='odf')

                # Verifica se o DataFrame contém dados
                if not dados.empty:
                    self.militar = {}  # Inicializa o dicionário vazio

                    # Itera sobre as linhas do DataFrame e carrega os dados criptografados
                    for _, row in dados.iterrows():
                        usuario = str(row.get('Usuario')).strip()  # Converte para string e remove espaços em branco
                        senha = row.get('Senha')

                        # Certifica-se de que usuário e senha não estejam vazios antes de adicionar
                        if usuario and senha:
                            self.militar[usuario] = senha

                    print("Militares carregados:", self.militar)  # Exibe os dados carregados para verificação
                else:
                    print('Nenhum dado encontrado para militares.')
            else:
                print(f'O arquivo {fsave} não existe.')
        except Exception as e:
            print(f'Erro ao carregar dados dos militares: {e}')

    def salvar_militares(self):
        try:
            fsave = 'militares.ods'
            # Criação do DataFrame com as informações dos militares (usuário e senha criptografada)
            dados = pd.DataFrame([
                {'Usuario': usuario, 'Senha': senha}  # Senha já criptografada
                for usuario, senha in self.militar.items()
            ])
            # Salvamento dos dados na planilha
            with pd.ExcelWriter(fsave, engine='odf') as writer:
                dados.to_excel(writer, sheet_name="Militar", index=False)
            print('Dados dos militares salvos com sucesso')
        except Exception as e:
            print(f'Erro ao salvar dados dos militares: {e}')

    # ------------------- Funções de Interface Gráfica -------------------

    def inicializar_interface(self):
        largura_tela = self.root.winfo_screenwidth()
        altura_tela = self.root.winfo_screenheight()

        posicao_x = (largura_tela - self.largura_janela) // 2
        posicao_y = (altura_tela - self.altura_janela) // 2

        self.root.geometry(f"{self.largura_janela}x{self.altura_janela}+{posicao_x}+{posicao_y}")
        self.root.resizable(False, False)

        #------------------------------Posicionamento das Imagens---------------------------------
        # Posicionando a primeira imagem na tela com coordenadas x e y (((MEU LOGO)))
        x_pos1, y_pos1 = 10, 20  # Substitua pelos valores desejados
        if hasattr(self, 'image_tk'):
            self.label_img1 = tk.Label(self.root, image=self.image_tk)
            self.label_img1.place(x=x_pos1, y=y_pos1)  # Posiciona a imagem nas coordenadas especificadas
        else:
            print("A imagem MEU LOGO não foi carregada corretamente.")

        # Posicionando a quarta imagem na tela com coordenadas x e y diferentes (((CEPESFN)))
        x_pos3, y_pos3 = 570, 8  # Substitua pelos valores desejados
        if hasattr(self, 'image3_tk'):
            self.label_img3 = tk.Label(self.root, image=self.image3_tk)
            self.label_img3.place(x=x_pos3, y=y_pos3)  # Posiciona a imagem nas coordenadas especificadas
        else:
            print("A imagem CEPESFN não foi carregada corretamente.")

        #-------------------------------Rótulos dos Nomes-----------------------------------
        # Títulos
        titulo = tk.Label(self.root, text="BEM VINDO, CADASTRO DE DOCUMENTOS", font=self.FONT_STYLE, fg=self.FONT_COLOR1)
        titulo.place(x=155, y=20)  # Ajuste x e y conforme necessário

        subtitulo = tk.Label(self.root, text="(((PROTÓTIPO)))", font=self.FONT_STYLE1, fg=self.FONT_COLOR3)
        subtitulo.place(x=260, y=60)  # Ajuste x e y conforme necessário

        # Rótulos e entradas de login
        rotulo_usuario = tk.Label(self.root, text="Usuário:", font=self.FONT_STYLE1, fg=self.FONT_COLOR1)
        rotulo_usuario.place(x=220, y=100)  # Ajuste x e y conforme necessário

        self.entrada_usuario = tk.Entry(self.root, font=self.FONT_STYLE2, fg=self.FONT_COLOR1)
        self.entrada_usuario.place(x=285, y=103, width=100)  # Ajuste x, y e width conforme necessário

        rotulo_senha = tk.Label(self.root, text="Senha:", font=self.FONT_STYLE1, fg=self.FONT_COLOR1)
        rotulo_senha.place(x=220, y=140)  # Ajuste x e y conforme necessário

        self.entrada_senha = tk.Entry(self.root, show="*", font=self.FONT_STYLE2, fg=self.FONT_COLOR1)
        self.entrada_senha.place(x=285, y=143, width=100)  # Ajuste x, y e width conforme necessário

        # Botão de login
        botao_login = tk.Button(self.root, text="Login", width=8, command=self.verificar_login, font=self.FONT_STYLE2,
                                fg=self.FONT_COLOR1)
        botao_login.place(x=300, y=180)  # Ajuste x e y conforme necessário

        # Botões adicionais para o administrador
        self.botao_cadastrar = tk.Button(self.root, text="Cadastrar Usuário", command=self.cadastrar_militar,
                                         font=self.FONT_STYLE2, fg=self.FONT_COLOR1)
        self.botao_cadastrar.place(x=110, y=220)  # Ajuste x e y conforme necessário(tem que ajustar a posição tambem em login sucesso)
        self.botao_cadastrar.place_forget()  # Esconde o botão inicialmente

        self.botao_excluir = tk.Button(self.root, text="Excluir Usuário", command=self.excluir_militar,
                                       font=self.FONT_STYLE2, fg=self.FONT_COLOR1)
        self.botao_excluir.place(x=300, y=220)  # Ajuste x e y conforme necessário(tem que ajustar a posição tambem em login sucesso)
        self.botao_excluir.place_forget()  # Esconde o botão inicialmente

        self.botao_atualizar = tk.Button(self.root, text="Atualizar Admin", command=self.atualizar_administrador,
                                         font=self.FONT_STYLE2, fg=self.FONT_COLOR2)
        self.botao_atualizar.place(x=460, y=220)  # Ajuste x e y conforme necessário(tem que ajustar a posição tambem em login sucesso)
        self.botao_atualizar.place_forget()  # Esconde o botão inicialmente

    #----------------Inicialização do AppBravo-----------------------------------------
    def iniciar_app_bravo(self):
        self.root.withdraw()  # Oculta a janela principal
        new_root = tk.Toplevel()  # Cria uma nova janela (Toplevel) para o AppBravo
        new_root.title("Cadastro de Documentos")
        new_root.geometry("960x600")

        app_bravo = AppBravo(new_root)  # Inicia o AppBravo com a nova janela

        # Aqui o código para ajudar a fechar o diretorio application
        new_root.protocol("WM_DELETE_WINDOW", self.on_closing_app_bravo)


# ------------------- Funções de Verificação de Login -------------------
    def verificar_login(self):
        try:
            usuario = str(self.entrada_usuario.get()).strip()  # Converte para string e remove espaços em branco
            senha = self.entrada_senha.get()

            # Verifica se o administrador já está cadastrado
            if not hasattr(self, 'admin_user') or not hasattr(self, 'admin_senha'):
                resposta = messagebox.askyesno("Nenhum Administrador Cadastrado",
                                               "Nenhum administrador cadastrado. Deseja cadastrar agora?")
                if resposta:
                    self.cadastrar_administrador()
                return

            # Verifica as credenciais do administrador
            if usuario == getattr(self, 'admin_user', None) and senha == self.descriptografar_senha(
                    getattr(self, 'admin_senha', None)):
                self.login_sucesso(administrador=True)
                return

            # Verifica as credenciais de um usuário militar
            if usuario in self.militar:
                senha_criptografada = self.militar[usuario]
                if self.descriptografar_senha(senha_criptografada) == senha:
                    self.login_sucesso(administrador=False)
                else:
                    messagebox.showerror("Login", "Usuário ou senha incorretos. Tente novamente.")
            else:
                messagebox.showerror("Login", "Usuário não cadastrado.")

        except Exception as e:
            print(f"Erro ao logar: {e}")

    def login_sucesso(self, administrador=False):
        if administrador:
            messagebox.showinfo("Login", "Login como Administrador bem-sucedido!")

            # Exibe os botões de funcionalidades exclusivas do administrador
            self.botao_cadastrar.place(x=110, y=260)  # Ajuste x e y conforme necessário
            self.botao_excluir.place(x=300, y=260)  # Ajuste x e y conforme necessário
            self.botao_atualizar.place(x=460, y=260)  # Ajuste x e y conforme necessário
        else:
            messagebox.showinfo("Login", "Login bem-sucedido!")

            # Inicia a interface padrão para o usuário comum
            self.iniciar_app_bravo()

        # ------------------- Funções de Cadastro e Atualização do Administrador -------------------
    def cadastrar_administrador(self):
        nova_tela = tk.Toplevel(self.root)
        nova_tela.title("Cadastro do Administrador")
        nova_tela.geometry("300x150")
        nova_tela.resizable(False, False)

        tk.Label(nova_tela, text="Novo Usuário Administrador:", font=self.FONT_STYLE2).place(x=50, y=5)
        entrada_novo_usuario = tk.Entry(nova_tela, font=self.FONT_STYLE2)
        entrada_novo_usuario.place(x=90, y=30, width=120)

        tk.Label(nova_tela, text="Nova Senha:", font=self.FONT_STYLE2).place(x=100, y=55)
        entrada_nova_senha = tk.Entry(nova_tela, show="*", font=self.FONT_STYLE2)
        entrada_nova_senha.place(x=90, y=80, width=120)

        def salvar_novo_administrador():
            novo_usuario = entrada_novo_usuario.get()
            nova_senha = entrada_nova_senha.get()
            if novo_usuario and nova_senha:
                self.admin_user = novo_usuario
                self.admin_senha = self.criptografar_senha(nova_senha)
                self.salvar_administrador()
                messagebox.showinfo("Sucesso", "Administrador cadastrado com sucesso!")
                nova_tela.destroy()
            else:
                messagebox.showerror("Erro", "Preencha todos os campos.")

        tk.Button(nova_tela, text="Salvar", width=10, command=salvar_novo_administrador).place(x=110, y=115)

    def atualizar_administrador(self):
        nova_tela = tk.Toplevel(self.root)
        nova_tela.title("Atualizar Administrador")
        nova_tela.geometry("300x150")
        nova_tela.resizable(False, False)

        tk.Label(nova_tela, text="Atualizar Usuário Administrador:", font=self.FONT_STYLE2).place(x=50, y=5)
        entrada_novo_usuario = tk.Entry(nova_tela, font=self.FONT_STYLE2)
        entrada_novo_usuario.place(x=90, y=30, width=120)
        entrada_novo_usuario.insert(0, getattr(self, 'admin_user', ''))

        tk.Label(nova_tela, text="Atualizar Senha:", font=self.FONT_STYLE2).place(x=100, y=55)
        entrada_nova_senha = tk.Entry(nova_tela, show="*", font=self.FONT_STYLE2)
        entrada_nova_senha.place(x=90, y=80, width=120)

        def salvar_atualizacao_administrador():
            novo_usuario = entrada_novo_usuario.get()
            nova_senha = entrada_nova_senha.get()
            if novo_usuario and nova_senha:
                self.admin_user = novo_usuario
                self.admin_senha = self.criptografar_senha(nova_senha)
                self.salvar_administrador()
                messagebox.showinfo("Sucesso", "Administrador atualizado com sucesso!")
                nova_tela.destroy()
            else:
                messagebox.showerror("Erro", "Preencha todos os campos.")

        tk.Button(nova_tela, text="Salvar", width=10, command=salvar_atualizacao_administrador).place(x=110, y=115)

    def cadastrar_militar(self):
        nova_tela = tk.Toplevel(self.root)
        nova_tela.title("Cadastrar Novo Militar")
        nova_tela.geometry("300x150")
        nova_tela.resizable(False, False)

        tk.Label(nova_tela, text="Novo Militar:", font=self.FONT_STYLE2).place(x=110, y=5)
        entrada_novo_militar = tk.Entry(nova_tela, font=self.FONT_STYLE2)
        entrada_novo_militar.place(x=90, y=30, width=120)

        tk.Label(nova_tela, text="Nova Senha:", font=self.FONT_STYLE2).place(x=110, y=55)
        entrada_nova_senha = tk.Entry(nova_tela, show="*", font=self.FONT_STYLE2)
        entrada_nova_senha.place(x=90, y=80, width=120)

        def salvar_novo_militar():
            novo_militar = entrada_novo_militar.get()
            nova_senha = entrada_nova_senha.get()
            if novo_militar and nova_senha:
                if not hasattr(self, 'militar'):
                    self.militar = {}
                self.militar[novo_militar] = self.criptografar_senha(nova_senha)
                self.salvar_militares()  # Salva os militares após o cadastro
                messagebox.showinfo("Sucesso", "Militar cadastrado com sucesso!")
                nova_tela.destroy()
            else:
                messagebox.showerror("Erro", "Preencha todos os campos.")

        tk.Button(nova_tela, text="Salvar", width=10, command=salvar_novo_militar).place(x=110, y=115)

    def excluir_militar(self):
        nova_tela = tk.Toplevel(self.root)
        nova_tela.title("Excluir Militar")
        nova_tela.geometry("300x150")
        nova_tela.resizable(False, False)

        tk.Label(nova_tela, text="Militar para Excluir:", font=self.FONT_STYLE2).place(x=90, y=20)
        entrada_militar_excluir = tk.Entry(nova_tela, font=self.FONT_STYLE2)
        entrada_militar_excluir.place(x=70, y=40, width=160)

        def confirmar_exclusao():
            militar = entrada_militar_excluir.get()
            if militar in getattr(self, 'militar', {}):
                del self.militar[militar]  # Remove o militar do dicionário
                self.salvar_militares()  # Salva a lista atualizada
                messagebox.showinfo("Sucesso", "Militar excluído com sucesso!")
                nova_tela.destroy()
            else:
                messagebox.showerror("Erro", "Militar não encontrado.")

        tk.Button(nova_tela, text="Excluir", width=10, command=confirmar_exclusao).place(x=110, y=80)

    def resource_path(self, relative_path):
        """ Obtém o caminho absoluto do recurso, trabalhando para dev e PyInstaller """
        try:
            # PyInstaller cria um diretório temporário e armazena o caminho nele
            base_path = sys._MEIPASS
        except Exception:
            base_path = os.path.abspath(".")
        return os.path.join(base_path, relative_path)

    def set_icon(self, icon_filename):
        """Define o ícone da janela principal."""
        icon_path = self.resource_path(icon_filename)
        if os.path.exists(icon_path):
            if hasattr(self, 'root'):
                try:
                    # Tenta usar iconbitmap (funciona no Windows)
                    self.root.iconbitmap(icon_path)
                except Exception as e:
                    # Se falhar (Linux), tenta usar iconphoto com PNG
                    print(f"Aviso: iconbitmap não suportado neste sistema. Tentando alternativa...")
                    try:
                        # Procura por arquivo PNG alternativo
                        png_icon = icon_path.replace('.ico', '.png')
                        if not os.path.exists(png_icon):
                            # Tenta usar uma das imagens existentes
                            png_icon = self.resource_path("Log_Couti_01.png")
                        
                        if os.path.exists(png_icon):
                            icon_image = Image.open(png_icon)
                            icon_photo = ImageTk.PhotoImage(icon_image)
                            self.root.iconphoto(True, icon_photo)
                            # Manter referência para evitar garbage collection
                            self.root._icon_photo = icon_photo
                            print(f"Ícone configurado usando PNG: {png_icon}")
                        else:
                            print(f"Aviso: Ícone alternativo não encontrado. Continuando sem ícone.")
                    except Exception as e2:
                        print(f"Aviso: Não foi possível definir o ícone: {e2}")
            else:
                print("Janela principal não inicializada. O ícone não pôde ser definido.")
        else:
            print(f"Ícone não encontrado: {icon_path}")

    def on_closing(self):
        # Salve os dados e limpe recursos antes de fechar
        self.salvar_militares()
        self.root.destroy()

    def on_closing_app_bravo(self):
        self.salvar_militares()
        self.root.destroy()
        print("Fechando o AppBravo...")
        self.root.quit()  # Fecha a aplicação completamente


# ------------------- Inicialização da Aplicação -------------------
if __name__ == "__main__":
    root = tk.Tk()
    try:
        app = LoginApp(root)
        root.mainloop()
    except KeyboardInterrupt:
        print("Programa interrompido pelo usuário.")
    finally:
        # Adicione qualquer código de limpeza aqui
        print("Programa encerrado.")
        # Por exemplo, garantir que dados sejam salvos
