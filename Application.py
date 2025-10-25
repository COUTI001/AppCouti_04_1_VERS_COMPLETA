import datetime
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
from PIL import Image, ImageTk
from pip._internal.utils import logging
from tkcalendar import DateEntry
import os
import sys
import pyperclip #para utiliza a função copiar e colar

FONT_STYLE = ("Times New Roman", 10, "italic")
FONT_STYLE1 = ("Times New Roman", 14, "italic")
FONT_COLOR = "black"
FONT_COLOR1 = "yellow"
FONT_COLOR2 = "red"
FONT_COLOR3 = "blue"

class AppBravo:
    def __init__(self, win):
        self.win = win
        self.width = 960
        self.height = 600

        self.aplicar_imagem()
        self.centralizar_janela()
        self.init_frames()
        self.win.protocol("WM_DELETE_WINDOW", self.on_closing)

        # Configuração do rótulo
        self.label = tk.Label(self.win, text="(((Entrada de Documentos)))", font=FONT_STYLE, fg=FONT_COLOR)
        self.label.pack()

        #------------- Adicionando o ícone à janela------------------------------------
        self.set_icon("Mod_Log_02.ico")  # Substitua "Mod_Log_01.ico" pelo caminho do seu ícone

    #-----------------------Aplicando a imagem------------------------------------
    def aplicar_imagem(self):
        self.img_path = self.resource_path("Log_Couti_01.png")
        self.img_path3 = self.resource_path("Log_CPesFN_01.png")

        # ------------- Redimensiona a imagem conforme necessário----------------------
        try:
            self.image = Image.open(self.img_path)
            new_width, new_height = 350, 190  # Redimensione conforme necessário
            if (new_width, new_height) != self.image.size:
                self.image = self.image.resize((new_width, new_height), Image.Resampling.LANCZOS)
            self.image_tk = ImageTk.PhotoImage(self.image)

            #------------Logo CPes-----------------------
            # Carregando a terceira imagem CEPESFN
            self.image3 = Image.open(self.img_path3)
            new_width3, new_height3 = 90, 170  # Redimensione conforme necessário
            if (new_width3, new_height3) != self.image3.size:
                self.image3 = self.image3.resize((new_width3, new_height3), Image.Resampling.LANCZOS)  # Use PIL.Image.LANCZOS aqui
            self.image3_tk = ImageTk.PhotoImage(self.image3)

        except Exception as e:
            print(f"Erro ao carregar a imagem: {e}")
            self.image = Image.new("RGBA", (100, 100), (255, 255, 255, 0))
            self.image_tk = ImageTk.PhotoImage(self.image)

    #--------Criando o Caminho relativo para não haver conflito na hora e tornar em executável-----
    def resource_path(self, relative_path):
        try:
            base_path = sys._MEIPASS
        except Exception:
            base_path = os.path.abspath(".")
        return os.path.join(base_path, relative_path)

    def set_icon(self, icon_filename):
        """Define o ícone da janela principal."""
        icon_path = self.resource_path(icon_filename)
        if os.path.exists(icon_path):
            if hasattr(self, 'win'):
                try:
                    # Tenta usar iconbitmap (funciona no Windows)
                    self.win.iconbitmap(icon_path)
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
                            self.win.iconphoto(True, icon_photo)
                            # Manter referência para evitar garbage collection
                            self.win._icon_photo = icon_photo
                            print(f"Ícone configurado usando PNG: {png_icon}")
                        else:
                            print(f"Aviso: Ícone alternativo não encontrado. Continuando sem ícone.")
                    except Exception as e2:
                        print(f"Aviso: Não foi possível definir o ícone: {e2}")
            else:
                print("Janela principal não inicializada. O ícone não pôde ser definido.")
        else:
            print(f"Ícone não encontrado: {icon_path}")

    #----------- Organizar a janela------------------------------------------------
    def centralizar_janela(self):
        width_prime = self.win.winfo_screenwidth()
        height_prime = self.win.winfo_screenheight()
        width_x = (width_prime - self.width) // 2
        height_y = (height_prime - self.height) // 2
        self.win.geometry(f"{self.width}x{self.height}+{width_x}+{height_y}")

    #-------------------------Inicializando a imagem e rotulos--------------------------
    def init_frames(self):
        x_pos1, y_pos1 = 990, 300
        self.label_img1 = tk.Label(self.win, image=self.image_tk)
        self.label_img1.place(x=x_pos1, y=y_pos1)

        # Posicionando da terceira imagem na tela com coordenadas x e y diferentes (((PESCFN)))
        x_pos3, y_pos3 = 840, 20  # Substitua pelos valores desejados
        self.label_img3 = tk.Label(self.win, image=self.image3_tk)
        self.label_img3.place(x=x_pos3, y=y_pos3)  # Posiciona a segunda imagem nas coordenadas especificadas

        # Modelo de entradas para os nomes OM
        self.dados = [
            "AGBRAN","AGCATI","AGACRE","AGBJLP","AGCACE","AGOCIM","ADNEQU","ADNIND","ADNAFS","ADNCHI",
            "ADFCAN","1BtlInfFuzNav", "1BtlOpRib", "2BtlInfFuzNav", "2BtlOpRib", "3BtlInfFuzNav","3BtlOpRib",
            "BtlBldFuzNav","BtlCmdCtr","BtlVtrAnf","BtlComAe","BtlOpEspCFN","BtlLogFuzNav",
            "BtlEngFuzNav","BtlNav","BFNIG", "BFNIF", "BFNRM", "CiaPol", "CiaPolBtlNav", "CADIM", "CIASC", "CIAW",
            "CIAB", "CIAA", "CIAN", "CIAMPA", "CFAT", "CEFAN", "CNBW", "CPMM", "CDefNBQR-MB", "CDefNBQR-ARAMAR", "CMatFN",
            "CPesFN", "CGCFN", "CTDDCFN", "CN", "CIM" "CTecCFN", "ComOpNav", "ComDivanf", "ComFFE", "ComTrRef", "Com1DN",
            "Com2DN", "Com3DN", "Com4DN", "Com5DN", "Com6DN", "Com7DN", "Com8DN", "DAdM", "DEsnM", "DGMM", "DPM", "DCIM",
            "DGPM", "DepCMRJ", "DGDNTM", "DSM", "EN", "EMA", "EAMCE", "ERMRG", "ESM", "EME", "EGN", "EsIMAR", "EsqdVF-1",
            "EsqdHU-2", "GABMAR", "GCM", "CCE", "GCA", "GptFNB", "GptFNRJ", "GptFNRG", "GptFNSa", "GptFNS", "GptFNNa",
            "HNBe", "HCM", "HNMD", "MB", "MD", "NAOAR", "PAPEM", "PM", "SVPM", "SIM", "SNNF", "UMEM"
        ]

        # Rótulo da OM
        self.lblO_M = tk.Label(self.win, text="OM:", font=FONT_STYLE1, fg=FONT_COLOR)
        self.lblO_M.place(x=60, y=30)

        # Combobox para sugestões automáticas OM
        self.txtO_M = ttk.Combobox(self.win, width=15)
        self.txtO_M.place(x=101, y=35)

        # Preencher o Combobox com sugestões iniciais OM
        self.txtO_M['values'] = self.dados
        self.txtO_M.bind('<KeyRelease>', self.atualizar_sugestoes)

        #-----------------------Numero do Documento-----------------------------------------
        # Rótulo do N_DOC
        self.lblNDOC = tk.Label(self.win, text="N_DOC:", font=FONT_STYLE1, fg=FONT_COLOR)
        self.txtNDOC = tk.Entry(self.win, width=10)
        self.lblNDOC.place(x=229, y=30)
        self.txtNDOC.place(x=305, y=35)

        #--------------------Modelo de Entrada para os Tipos de Documentos------------
        # Modelo de entrada para os nomes dos documentos
        self.tipo = [
                     "1ºDespacho","2ºDespacho","3ºDespacho","4ºDespacho","5ºDespacho","6ºDespacho",
                     "Agenda Memoria","Apostila","Ata","Boletim", "Bono", "Carta","Circular","CPPJ",
                     "Comunicação","CP", "CI","Cópia de Fax", "Cópia Ofício","CE", "Convite","C/Despacho",
                     "Despacho", "Diversos","Doc Justiça","Memorando","Mensagem Transmitida", "Minuta de Bono","Norma",
                     "OS","Of", "OfExt","Ordem Movimento", "Ordem de Operação",
                     "Ordem do Dia","Ordem Interna","Parecer","Pedido de Acesso a Informação",
                     "Pedido de Modificação de Dados Cadastrais","PMDC", "PMDCB",
                     "Planilha","Planos","Portaria","Programa","Quadro","Relatório","REQ","Resolução"
            ]

        # Rótulo do TIPO_DOC
        self.lblTDOC = tk.Label(self.win, text="T_DOC:", font=FONT_STYLE1, fg=FONT_COLOR)
        self.lblTDOC.place(x=390, y=30)

        # Entrada e posição da caixa combobox T_DOC
        self.txtTDOC = ttk.Combobox(self.win, width=16)
        self.txtTDOC.place(x=464, y=35)

        # Preencher o Combobox com sugestões iniciais T_DOC
        self.txtTDOC['values'] = self.tipo

        # Vincular o evento de digitação na caixa de texto T_DOC
        self.txtTDOC.bind('<KeyRelease>', self.atualizar_tipos)

        #-----------------------------Data do Documento------------------------------------
        # Rótulo e para D_DOC
        self.lblDDOC = tk.Label(self.win, text="DATA_DOC:", font=FONT_STYLE1, fg=FONT_COLOR)
        self.lblDDOC.place(x=594, y=30)

        # Criação do DateEntry com idioma em português
        self.date_entry = DateEntry(self.win, width=12, background='darkblue', foreground='white', borderwidth=2,
                                    date_pattern='dd/MM/yyyy', locale='pt_BR')
        self.date_entry.place(x=706, y=34)

        #---------------------------------Número de Controle do Doc---------------------------
        # Rótulo e campo de entrada para o código
        self.lblNCTR = tk.Label(self.win, text="N_CONTR:", font=FONT_STYLE1, fg=FONT_COLOR)
        self.txtNCTR = tk.Entry(self.win, width=10)
        self.lblNCTR.place(x=60, y=130)
        self.txtNCTR.place(x=158, y=135)

        # Adiciona opções para escolha da letra inicial em cima do número de controle
        self.letra_inicial_var = tk.StringVar(value="D")  # valor padrão D
        self.letra_inicial_d = tk.Radiobutton(self.win, text="D", variable=self.letra_inicial_var, value="D",
                                              command=self.atualizar_codigo)
        self.letra_inicial_f = tk.Radiobutton(self.win, text="F", variable=self.letra_inicial_var, value="F",
                                              command=self.atualizar_codigo)
        self.letra_inicial_d.place(x=60, y=110)
        self.letra_inicial_f.place(x=110, y=110)

        # Adiciona campo para número sequencial
        self.numero_sequencial_var = tk.StringVar(value="1")  # Valor padrão inicial da sequência numérica
        self.lblNumeroSequencial = tk.Label(self.win, text="Número Sequencial:", font=FONT_STYLE1, fg=FONT_COLOR3)
        self.txtNumeroSequencial = tk.Entry(self.win, textvariable=self.numero_sequencial_var, width=8)
        self.lblNumeroSequencial.place(x=240, y=130)
        self.txtNumeroSequencial.place(x=401, y=135)

        # Adiciona evento de modificação ao campo de entrada do número sequencial
        self.txtNumeroSequencial.bind("<KeyRelease>", lambda event: self.atualizar_codigo(manual=True))

        #------------------------------Assunto do Documento---------------------------------------
        # Rótulo da ASSUNTO
        self.lblASS = tk.Label(self.win, text="ASSUNTO:", font=FONT_STYLE1, fg=FONT_COLOR)
        self.txtASS = tk.Entry(self.win, width=70)
        self.lblASS.place(x=60, y=222)
        self.txtASS.place(x=153, y=228)

        #---------------------------Recebedor do Doc----------------------------------
        # Rótulo COM O TEXTO PARA FIXAR O NOME
        self.lblREC = tk.Label(self.win, text="RECEBEDOR:", font=FONT_STYLE1, fg=FONT_COLOR)
        self.lblREC.place(x=470, y=130)

        # Lista de recebedores
        self.recebedor = ["           "]

        # Entrada e posição da caixa combobox REC
        self.txtREC = ttk.Combobox(self.win, width=15)
        self.txtREC.place(x=593, y=134)

        # Preencher o Combobox com sugestões iniciais REC
        self.txtREC['values'] = self.recebedor

        # Definir o campo da Combobox vazio no início
        self.txtREC.set('')

        # Vincular o evento de digitação na caixa de texto REC
        self.txtREC.bind('<KeyRelease>', self.atualizar_recebedor)

        #--------------------------------Data de Entrada Automatica do Doc------------------------
        # seja ela a data atual ou uma data carregada.
        self.lblDENT = tk.Label(self.win, text="DATA_ENTR:", font=FONT_STYLE1, fg=FONT_COLOR)
        self.lblDENT.place(x=645, y=222)

        self.txtDENT = tk.Label(self.win, font=FONT_STYLE1, fg=FONT_COLOR2)
        self.txtDENT.place(x=860, y=222)
        #------------------------------Lista com os Nomes na Grade (Treeview)---------------------------
        # Tupla que contém os nomes que serão exibidos na grade
        self.dadosColunas = ("OM", "N_DOC", "T_DOC", "D_DOC", "N_CONTR", "ASSUNTO", "REC", "D_ENTR")

        # Cria o widget para exibir os parâmetros
        self.treeMedias = ttk.Treeview(self.win, columns=self.dadosColunas, show='headings', selectmode='browse')

        # Cria a barra de rolagem vertical
        self.verscrlbar = ttk.Scrollbar(self.win, orient="vertical", command=self.treeMedias.yview)

        # Posiciona a barra de rolagem no lado direito da janela
        self.verscrlbar.pack(side='right', fill='y')

        # Configura a treeview para atualizar a barra de rolagem
        self.treeMedias.configure(yscrollcommand=self.verscrlbar.set)

        # Ajuste da largura e alinhamento das colunas
        for col in self.dadosColunas:
            self.treeMedias.heading(col, text=col)
            self.treeMedias.column(col, minwidth=5, width=80,
                                   anchor="center")  # Alinha o texto ao centro e define larguras adequadas

        self.treeMedias.place(x=50, y=320, width=850, height=245)  # Posiciona a Treeview na janela
        self.verscrlbar.place(x=900, y=320, height=245)  # Posição da barra de rolagem

        self.iid = 0
        self.id = 0
        self.dados_carregados = []
        # Configuração do logger

        #---------------------Inicialização de Algumas funções diretamente-----------------------------
        # inicialização das funções
        self.carregarDadosIniciais()
        #self.atualizarDados()
        self.carregar_numero_sequencial()


        self.treeMedias.bind("<ButtonRelease-1>", self.on_tree_select)# Adicionar evento de clique na TreeView

        self.dados_planilha = None  # Inicializar dados da planilha como None para importação

        #---------------------Botões de Acesso ao Programa---------------------------------------------------------
        # Botão de cadastro de documentos, com command=self. para utilizar a função cadastrardocumentos
        self.btnCopiar = tk.Button(self.win, text="Copiar", command=self.copiarDadosNC_Ass, font=FONT_STYLE, fg=FONT_COLOR)
        self.btnCopiar.place(x=587, y=222)

        self.btnCadastrar = tk.Button(self.win, text="Cadastrar", command=self.cadastrarDocumentos, font=FONT_STYLE, fg=FONT_COLOR)
        self.btnCadastrar.place(x=55, y=280)

        self.btnAlterar = tk.Button(self.win, text="Alterar", command=self.alterarDados, font=FONT_STYLE, fg=FONT_COLOR)
        self.btnAlterar.place(x=170, y=280)

        self.btnConsultar = tk.Button(self.win, text="Consultar", command=self.consultarDocumentos, font=FONT_STYLE, fg=FONT_COLOR)
        self.btnConsultar.place(x=270, y=280)

        self.btnAtualizar = tk.Button(self.win, text="Atualizar", command=self.excluirTodosDocumentos, font=FONT_STYLE, fg=FONT_COLOR2)
        self.btnAtualizar.place(x=723, y=132)

        self.btnExcluir = tk.Button(self.win, text="Excluir", command=self.excluirDocumentos, font=FONT_STYLE, fg=FONT_COLOR)
        self.btnExcluir.place(x=385, y=280)

        self.btnLimpar = tk.Button(self.win, text="Limpar", command=self.limpar_dados, font=FONT_STYLE, fg=FONT_COLOR)
        self.btnLimpar.place(x=490, y=280)

        self.btnImportar = tk.Button(self.win, text="Importar", command=self.importar_planilha, font=FONT_STYLE, fg=FONT_COLOR)
        self.btnImportar.place(x=595, y=280)

        self.btnSalvarP = tk.Button(self.win, text="SalvarP", command=self.salvarDadosPlan, font=FONT_STYLE, fg=FONT_COLOR)
        self.btnSalvarP.place(x=705, y=280)

        self.btnSalvarComo = tk.Button(self.win, text="Salvar Como", command=self.salvarComo, font=FONT_STYLE, fg=FONT_COLOR)
        self.btnSalvarComo.place(x=810, y=280)

    # Função para atualizar o rótulo da data de entrada

    def atualizar_data_entrada(self, dent=None):
        """Atualiza o rótulo da data de entrada com a data atual ou uma data carregada."""
        if dent:  # Se uma data foi passada (dados carregados)
            self.txtDENT.config(text=dent)
        else:  # Se não, usar a data atual
            data_hora_atual = datetime.datetime.now().strftime("%d/%m/%Y")
            self.txtDENT.config(text=data_hora_atual)

    #------------------------------Função de Carregar os Dados----------------------------------------------
    def carregarDadosIniciais(self):
        try:
            fsave = 'planilhaDocumentos.ods'
            dados = pd.read_excel(fsave, engine='odf')

            # Exibir os dados lidos da planilha para conferência
            print("Dados lidos da planilha:")
            print(dados)

            # Função para verificar e formatar datas
            def formatar_data(data):
                if pd.isnull(data) or data == '':
                    return ''  # Retorna string vazia se não houver data
                try:
                    return pd.to_datetime(data, dayfirst=True, errors='coerce').strftime('%d/%m/%Y')
                except Exception as e:
                    print(f"Erro ao formatar data: {e}")
                    return ''  # Retorna string vazia se houver erro

            for i in range(len(dados)):
                om = dados["OM"][i]
                ndoc = str(dados["N_DOC"][i])
                tdoc = str(dados["T_DOC"][i])
                ddoc = formatar_data(dados["D_DOC"][i])  # Usa a função para formatar D_DOC
                nctr = dados["N_CONTR"][i]
                assunto = dados["ASSUNTO"][i]
                recebedor = dados["REC"][i]

                # Formatação da data de entrada
                dent = formatar_data(dados["D_ENTR"][i]) if "D_ENTR" in dados.columns else ''

                # Verificar se os dados carregados são coerentes
                #print(f"Carregando documento {nctr} com data de entrada: {dent}")

                # Insira todos os valores na Treeview, incluindo o recebedor e dent
                self.treeMedias.insert('', 'end', iid=self.iid,
                                       values=(om, ndoc, tdoc, ddoc, nctr, assunto, recebedor, dent))
                self.iid += 1
                self.id += 1

            # Armazenar os dados carregados na variável self.dados_carregados
            self.dados_carregados = dados.fillna('').to_dict('records')

        except FileNotFoundError as e:
            print(f'Arquivo não encontrado: {e}')
        except pd.errors.EmptyDataError as e:
            print(f'Planilha vazia: {e}')
        except Exception as e:
            print(f'Erro ao carregar dados: {e}')
    #--------------------------------Cadastrar os Doc---------------------------------------------------
    def cadastrarDocumentos(self):
        try:
            data_atual = datetime.datetime.now().strftime("%d/%m/%Y")

            # Capturar os dados dos campos de entrada
            om = self.txtO_M.get().strip()
            ndoc = self.txtNDOC.get().strip()
            tdoc = self.txtTDOC.get().strip()
            ddoc = self.date_entry.get_date().strftime('%d/%m/%Y') if self.date_entry.get_date() else ''
            nctr = self.txtNCTR.get().strip()
            assunto = self.txtASS.get().strip()
            recebedor = self.txtREC.get().strip()

            # Verificar se todos os campos foram preenchidos
            if not (om and ndoc and tdoc and ddoc and nctr and assunto and recebedor):
                messagebox.showerror("Dados Incompletos", "Preencha todos os Campos.")
                return

            # Verificar se o documento já existe na Treeview
            for item in self.treeMedias.get_children():
                item_values = self.treeMedias.item(item, 'values')
                if item_values[4] == nctr:  # Se o documento já existe, não cadastrar novamente
                    messagebox.showerror("Erro", "Documento já cadastrado.")
                    return

            # Usar sempre a data atual para novos cadastros
            dent = data_atual

            # Inserir o documento na Treeview
            self.treeMedias.insert('', 'end', iid=self.iid,
                                   values=(om, ndoc, tdoc, ddoc, nctr, assunto, recebedor, dent))

            # Adicionar o documento à lista completa de dados carregados
            self.dados_carregados.append({  # Certifique-se de que está usando um dicionário
                "OM": om,
                "N_DOC": ndoc,
                "T_DOC": tdoc,
                "D_DOC": ddoc,
                "N_CONTR": nctr,
                "ASSUNTO": assunto,
                "REC": recebedor,
                "D_ENTR": dent  # Aqui usamos a data de entrada
            })

            # Atualizar os contadores
            self.iid += 1
            self.id += 1

            # Atualizar o rótulo da data de entrada na interface(((AQUI ATUALIZ A DAT ENTR AO CADASTRAR)))
            self.lblDENT.config(text=f"DATA_ENTR: {dent}", fg=FONT_COLOR2)
            print("Documento salvo com sucesso!")

            # Salvar os dados no arquivo
            self.fSalvarDados()

        except Exception as e:
            logging.error(f"Erro ao salvar documento: {e}")
            messagebox.showerror("Erro", "Erro ao salvar documento")

        finally:
            # Limpar os campos de entrada
            self.limpar_campos()

    #--------------------------------------Salvar os Dados na planilha-----------------------------------------
    def fSalvarDados(self):
        try:
            fsave = 'planilhaDocumentos.ods'

            # Verificar se self.dados_carregados foi atualizado corretamente
            if not self.dados_carregados:
                raise ValueError("Não há dados para salvar.")

            # Verificar a estrutura dos dados carregados antes de criar o DataFrame
            for item in self.dados_carregados:
                if not all(col in item for col in self.dadosColunas):
                    raise ValueError(f"Erro: O item {item} não contém todas as colunas esperadas: {self.dadosColunas}")

            # Certifique-se de que os dados estão no formato correto para criar um DataFrame
            df = pd.DataFrame(self.dados_carregados)

            # Verificar se as colunas estão corretas
            if not all(col in df.columns for col in self.dadosColunas):
                colunas_faltando = [col for col in self.dadosColunas if col not in df.columns]
                raise ValueError(f"Algumas colunas não estão presentes nos dados: {colunas_faltando}")

            # Verificação adicional para tratamento de datas em D_DOC e D_ENTR
            for col_data in ['D_DOC', 'D_ENTR']:
                if col_data in df.columns:
                    # Verificar se há datas inválidas ou ausentes
                    datas_invalidas = df[col_data].isnull() | (df[col_data] == '') | (df[col_data] == 'NaT')
                    if datas_invalidas.any():
                        raise ValueError(f"Alguns valores de data na coluna {col_data} estão inválidos ou faltando.")

                    # Converter strings para datas, valores inválidos viram NaT
                    df[col_data] = pd.to_datetime(df[col_data], format='%d/%m/%Y', errors='coerce')

                    # Verificar se ainda há datas inválidas após a conversão
                    if df[col_data].isnull().any():
                        raise ValueError(
                            f"Alguns valores de data na coluna {col_data} estão inválidos ou não puderam ser convertidos.")

            # Garantir que as datas estejam no formato correto de string ao salvar
            df['D_ENTR'] = df['D_ENTR'].apply(lambda x: x.strftime('%d/%m/%Y') if isinstance(x, pd.Timestamp) else x)
            df['D_DOC'] = df['D_DOC'].apply(lambda x: x.strftime('%d/%m/%Y') if isinstance(x, pd.Timestamp) else x)

            # Salvar a planilha em formato ODS
            with pd.ExcelWriter(fsave, engine='odf') as writer:
                df.to_excel(writer, sheet_name='Documentos', index=False)

            print('Dados salvos com sucesso')

        except Exception as e:
            print(f'Não foi possível salvar os dados: {e}')

    #-----------------Caso queira salvar a importação da planilha perderei os dados anteriores-------------
    def salvarDadosPlan(self):
        try:
            fsave = 'planilhaDocumentos.ods'

            # Verificar se a lista de dados carregados está preenchida
            if not self.dados_carregados:
                raise ValueError("Não há dados para salvar.")

            # Mostrar mensagem de aviso antes de salvar
            if messagebox.askyesno("Atenção", "A Planilha Anterior será Perdida. Tem certeza desta Ação?"):
                # Certifique-se de que todos os dados necessários estão presentes em cada item
                for item in self.dados_carregados:
                    if not all(col in item for col in self.dadosColunas):
                        raise ValueError(f"O item {item} não contém todas as colunas esperadas: {self.dadosColunas}")

                # Verificar a estrutura dos dados e preparar para o DataFrame
                df = pd.DataFrame(self.dados_carregados)

                # Verificar se as colunas estão corretas
                if not all(col in df.columns for col in self.dadosColunas):
                    colunas_faltando = [col for col in self.dadosColunas if col not in df.columns]
                    raise ValueError(f"Algumas colunas estão faltando nos dados: {colunas_faltando}")

                # Garantir que as colunas de datas estão no formato correto
                for col_data in ['D_DOC', 'D_ENTR']:
                    if col_data in df.columns:
                        # Converter strings para datas
                        df[col_data] = pd.to_datetime(df[col_data], format='%d/%m/%Y', errors='coerce')

                        # Verificar datas inválidas
                        if df[col_data].isnull().any():
                            raise ValueError(
                                f"Alguns valores de data na coluna {col_data} são inválidos ou não puderam ser convertidos.")

                        # Converter datas de volta para strings no formato desejado
                        df[col_data] = df[col_data].apply(
                            lambda x: x.strftime('%d/%m/%Y') if isinstance(x, pd.Timestamp) else x)

                # Salvar a planilha no formato ODS
                with pd.ExcelWriter(fsave, engine='odf') as writer:
                    df.to_excel(writer, sheet_name='Documentos', index=False)

                print('Dados salvos com sucesso')

        except Exception as e:
            print(f'Não foi possível salvar os dados: {e}')

    #-------------------Função de Copiar o Número de Contr/ Assunto para fora do programa-----------------------
    def copiarDadosNC_Ass(self):
        try:
            # Capturar os dados dos campos de entrada
            nctr = self.txtNCTR.get().strip()
            assunto = self.txtASS.get().strip()

            # Verificar se os campos não estão vazios
            if not nctr or not assunto:
                messagebox.showwarning("Dados Incompletos", "Preencha os campos antes de copiar.")
                return

            # Criar uma string formatada para copiar
            dados_para_copiar = f"{nctr} - {assunto}"

            # Copiar os dados para a área de transferência
            pyperclip.copy(dados_para_copiar)

            # Mensagem de confirmação
            messagebox.showinfo("Sucesso", "Dados copiados para a área de transferência.")

        except Exception as e:
            logging.error(f"Erro ao copiar dados: {e}")
            messagebox.showerror("Erro", "Erro ao copiar dados")

    #-------------------------Altera os dados na Planilha----------------------------------------------------
    def alterarDados(self):
        try:
            selected_item = self.treeMedias.selection()[0]
            valores = self.treeMedias.item(selected_item)['values']

            # Atualizar os campos de entrada com os valores selecionados
            self.txtO_M.delete(0, 'end')
            self.txtNDOC.delete(0, 'end')
            self.txtTDOC.delete(0, 'end')
            self.txtNCTR.delete(0, 'end')
            self.txtASS.delete(0, 'end')
            self.txtREC.delete(0, 'end')

            # Setar a data atual como a data de modificação
            self.date_entry.set_date(datetime.date.today())

            # Preencher os campos com os valores do item selecionado
            self.txtO_M.insert(0, valores[0])
            self.txtNDOC.insert(0, valores[1])
            self.txtTDOC.insert(0, valores[2])
            self.txtNCTR.insert(0, valores[4])
            self.txtASS.insert(0, valores[5])
            self.txtREC.insert(0, valores[6])

            # Alterar o botão para "Salvar Alterações" e definir a função associada
            self.btnAlterar.config(text='Salvar Alt', command=lambda: self.salvarAlteracoes(selected_item))
        except IndexError:
            print('Nenhum item selecionado')
        except Exception as e:
            print(f'Erro ao atualizar dados: {e}')

    #------------------------Salva as Alterações Feitas------------------------------------------------------
    def salvarAlteracoes(self, item_id):
        try:
            # Obter a data atual para a data de entrada atualizada
            data_atual = datetime.datetime.now().strftime("%d/%m/%Y")

            # Capturar os dados dos campos de entrada
            om = self.txtO_M.get().strip()
            ndoc = self.txtNDOC.get().strip()
            tdoc = self.txtTDOC.get().strip()
            ddoc = self.date_entry.get_date().strftime('%d/%m/%Y') if self.date_entry.get_date() else ''
            nctr = self.txtNCTR.get().strip()
            assunto = self.txtASS.get().strip()
            recebedor = self.txtREC.get().strip()

            # Verificar se o item_id é válido
            if item_id not in self.treeMedias.get_children():
                raise ValueError("O item selecionado não é válido.")

            # Atualizar os valores na TreeView com os novos dados
            self.treeMedias.item(item_id, values=(om, ndoc, tdoc, ddoc, nctr, assunto, recebedor, data_atual))

            # Atualizar os dados em self.dados_carregados
            for index, data in enumerate(self.dados_carregados):
                # Verificar se o documento a ser alterado corresponde ao N_CONTR do item selecionado
                if data["N_CONTR"] == nctr:
                    # Atualizar os valores do documento
                    self.dados_carregados[index] = {
                        "OM": om,
                        "N_DOC": ndoc,
                        "T_DOC": tdoc,
                        "D_DOC": ddoc,
                        "N_CONTR": nctr,
                        "ASSUNTO": assunto,
                        "REC": recebedor,
                        "D_ENTR": data_atual  # Atualizar a data de entrada com a data atual
                    }
                    break  # Parar a iteração após encontrar o item correspondente

            # Restaurar o texto do botão de volta para "Alterar"
            self.btnAlterar.config(text='Alterar')

            # Atualizar o rótulo da data de entrada na interface
            self.lblDENT.config(text=f"DATA_ENTR: {data_atual}")

            # Salvar os dados atualizados na planilha
            self.fSalvarDados()

            print('Alterações salvas com sucesso')

        except Exception as e:
            print(f'Erro ao salvar alterações: {e}')

        finally:
            # Limpar os campos de entrada após salvar as alterações
            self.limpar_campos()

    #--------------------------------Limpa os dados de Entrada--------------------------------------------
    def limpar_dados(self):
        try:
            # Limpar apenas os campos de entrada, sem deletar os dados da Treeview
            fsave = 'planilhaDocumentos.ods'
            if not os.path.exists(fsave):
                print(f"O arquivo {fsave} não foi encontrado.")
                return

            dados = pd.read_excel(fsave, engine='odf')
            self.limpar_campos()

            # Limpar a Treeview e a lista `self.dados_carregados`
            self.treeMedias.delete(*self.treeMedias.get_children())
            self.dados_carregados = []  # Limpeza necessária aqui também

            # Certifique-se de que `iid` e `id` estão inicializadas antes do loop
            if not hasattr(self, 'iid'):
                self.iid = 0
            if not hasattr(self, 'id'):
                self.id = 0

            for i in range(len(dados)):
                om = dados["OM"][i]
                ndoc = str(dados["N_DOC"][i])
                tdoc = str(dados["T_DOC"][i])
                ddoc = pd.to_datetime(dados["D_DOC"][i], dayfirst=True).strftime('%d/%m/%Y')
                nctr = dados["N_CONTR"][i]
                assunto = dados["ASSUNTO"][i]
                recebedor = dados["REC"][i]

                dent = dados["D_ENTR"][i] if "D_ENTR" in dados.columns and pd.notna(
                    dados["D_ENTR"][i]) else datetime.datetime.now().strftime("%d/%m/%Y")

                # Inserir todos os valores na Treeview, incluindo o recebedor e dent
                self.treeMedias.insert('', 'end', iid=self.iid,
                                       values=(om, ndoc, tdoc, ddoc, nctr, assunto, recebedor, dent))

                # Adicionar os dados à lista como dicionário, e não tupla
                self.dados_carregados.append({
                    "OM": om,
                    "N_DOC": ndoc,
                    "T_DOC": tdoc,
                    "D_DOC": ddoc,
                    "N_CONTR": nctr,
                    "ASSUNTO": assunto,
                    "REC": recebedor,
                    "D_ENTR": dent
                })

                self.iid += 1
                self.id += 1

        except Exception as e:
            print(f'Erro ao Limpar: {e}')

# Esta função é responsável por limpar os campos de entrada no formulário, preparando-os para um novo cadastro.

    def limpar_campos(self):
        self.txtO_M.delete(0, 'end')
        self.txtNDOC.delete(0, 'end')
        self.txtTDOC.delete(0, 'end')
        self.date_entry.set_date(datetime.date.today())
        self.txtNCTR.delete(0, 'end')
        self.txtASS.delete(0, 'end')
        self.txtREC.delete(0, 'end')

    #-------------------------------------------------------------------------------------------------------------
    def on_tree_select(self, event):
        try:
            # Obter o item selecionado
            selected_item = self.treeMedias.selection()
            if not selected_item:
                print("Nenhum item selecionado")
                return

            selected_item = selected_item[0]
            valores = self.treeMedias.item(selected_item, 'values')

            # Limpar os campos de entrada
            self.limpar_campos()

            # Verificar e converter a data para exibição correta no campo de data
            try:
                if valores[3]:  # Certifique-se de que o valor da data não esteja vazio
                    data_formatada = datetime.datetime.strptime(valores[3], '%d/%m/%Y').date()
                    self.date_entry.set_date(data_formatada)
                else:
                    # Caso não haja data no documento, deixar o campo vazio
                    self.date_entry.set_date('')
            except ValueError as e:
                print(f"Erro ao converter a data: {valores[3]} - {e}")

            # Inserir os valores nos campos correspondentes
            self.txtO_M.insert(0, valores[0])
            self.txtNDOC.insert(0, valores[1])
            self.txtTDOC.insert(0, valores[2])
            self.txtNCTR.insert(0, valores[4])
            self.txtASS.insert(0, valores[5])
            self.txtREC.insert(0, valores[6])

        except IndexError:
            print("Nenhum item selecionado")
        except Exception as e:
            print(f"Erro ao selecionar item: {e}")

    #----------------------------------Pesquisa o Doc pelo N_DOC/N_CONTR/ASSUN---------------------------------
    def consultarDocumentos(self):
        try:
            # Captura os campos de entrada necessários para a consulta
            ndoc_input = self.txtNDOC.get().strip()
            tdoc_input = self.txtTDOC.get().strip()
            nctr_input = self.txtNCTR.get().strip()
            assunto_input = self.txtASS.get().strip()

            # Verifica se pelo menos um dos campos está preenchido
            if not (ndoc_input or tdoc_input or nctr_input or assunto_input):
                messagebox.showerror("Erro",
                                     "Preencha pelo menos um dos campos: N_DOC, T_DOC ou N_CONTR para realizar a consulta.")
                return

            # Limpa a TreeView antes de exibir os novos resultados
            self.treeMedias.delete(*self.treeMedias.get_children())

            found = False  # Flag para verificar se algum documento foi encontrado

            # Itera sobre os dados carregados e verifica correspondências
            for doc in self.dados_carregados:
                # Verifica se os campos existem no dicionário
                ndoc = doc.get('N_DOC', '')
                tdoc = doc.get('T_DOC', '')
                nctr = doc.get('N_CONTR', '')
                assunto = doc.get('ASSUNTO', '')
                ddoc = doc.get('D_DOC', '')
                dent = doc.get('D_ENTR', '')

                # Condição: verifica correspondência com base em um dos campos preenchidos
                if (ndoc_input and ndoc_input == str(ndoc)) or \
                        (tdoc_input and tdoc_input == str(tdoc)) or \
                        (nctr_input and nctr_input == str(nctr)) or \
                        (assunto_input and assunto_input == str(assunto)):

                    # Formatação das datas, se existirem e forem válidas
                    doc_ddoc_formatada = ''
                    doc_dent_formatada = ''

                    if ddoc:
                        try:
                            doc_ddoc_formatada = pd.to_datetime(ddoc, dayfirst=True, errors='coerce').strftime(
                                '%d/%m/%Y')
                        except ValueError:
                            print(f"Data inválida em D_DOC: {ddoc}")

                    if dent:
                        try:
                            doc_dent_formatada = pd.to_datetime(dent, dayfirst=True, errors='coerce').strftime(
                                '%d/%m/%Y')
                        except ValueError:
                            print(f"Data inválida em D_ENTR: {dent}")

                    # Insere os valores encontrados na TreeView
                    self.treeMedias.insert('', 'end', values=(
                        doc.get('OM', ''), ndoc, tdoc, doc_ddoc_formatada, nctr, assunto,
                        doc.get('REC', ''), doc_dent_formatada))

                    found = True  # Documento correspondente encontrado

            # Se nenhum documento foi encontrado
            if not found:
                messagebox.showinfo("Documento não encontrado",
                                    "Nenhum documento corresponde ao critério de pesquisa informado.")
                print('Nenhum documento encontrado.')
            else:
                print('Documentos encontrados e exibidos na TreeView.')

        except Exception as e:
            print(f'Erro ao consultar documentos: {e}')

    #--------------------------------Atualiza os Dados na Treeview------------------------------------------
    def atualizarDados(self):
        try:
            fsave = 'planilhaDocumentos.ods'
            if not os.path.exists(fsave):
                print(f"O arquivo {fsave} não foi encontrado.")
                return

            # Ler o arquivo ODS
            dados = pd.read_excel(fsave, engine='odf')

            # Limpar a Treeview e a lista `self.dados_carregados`
            self.treeMedias.delete(*self.treeMedias.get_children())
            self.dados_carregados = []  # Limpeza necessária aqui também

            # Certifique-se de que `iid` e `id` estão inicializadas antes do loop
            if not hasattr(self, 'iid'):
                self.iid = 0
            if not hasattr(self, 'id'):
                self.id = 0

            for i in range(len(dados)):
                om = dados["OM"][i]
                ndoc = str(dados["N_DOC"][i])
                tdoc = str(dados["T_DOC"][i])
                ddoc = pd.to_datetime(dados["D_DOC"][i], dayfirst=True).strftime('%d/%m/%Y')
                nctr = dados["N_CONTR"][i]
                assunto = dados["ASSUNTO"][i]
                recebedor = dados["REC"][i]

                # Verificar se "DATA_ENTR" existe e se não está vazia, caso contrário, manter vazio
                if "D_ENTR" in dados.columns and pd.notna(dados["D_ENTR"][i]):
                    dent = pd.to_datetime(dados["D_ENTR"][i], dayfirst=True).strftime('%d/%m/%Y')
                else:
                    dent = ''  # Caso não haja uma data de entrada, deixar vazio

                # Inserir todos os valores na Treeview
                self.treeMedias.insert('', 'end', iid=self.iid,
                                       values=(om, ndoc, tdoc, ddoc, nctr, assunto, recebedor, dent))
                self.dados_carregados.append((om, ndoc, tdoc, ddoc, nctr, assunto, recebedor, dent))

                # Atualizar os contadores
                self.iid += 1
                self.id += 1

            print("Dados atualizados com sucesso!")

        except FileNotFoundError:
            print(f'O arquivo {fsave} não foi encontrado.')
        except Exception as e:
            print(f'Ainda não existem dados para carregar: {e}')

    #-------------------------------------Exclui os Doc--------------------------------------------------
    def excluirDocumentos(self):
        try:
            # Mostrar uma mensagem de confirmação antes de excluir todos os documentos
            if not messagebox.askyesno("Confirmação de Exclusão", "Deseja realmente excluir o documento?"):
                print("Operação de exclusão cancelada.")
                return

            selected_item = self.treeMedias.selection()
            if not selected_item:
                print("Nenhum item selecionado para exclusão")
                return

            selected_item = selected_item[0]
            values = self.treeMedias.item(selected_item, "values")

            # Encontrar e remover o item correspondente na lista `self.dados_carregados`
            for i in range(len(self.dados_carregados)):
                item = self.dados_carregados[i]
                # Verifique se o item encontrado na lista corresponde ao item selecionado
                # Ajuste os índices conforme necessário. Aqui assume-se que os valores relevantes estão nas posições corretas.
                if item["OM"] == values[0] and item["N_CONTR"] == values[4]:  # Ajuste conforme necessário

                    del self.dados_carregados[i]
                    break

            # Remover o item da Treeview
            self.treeMedias.delete(selected_item)

            # Salvar os dados atualizados
            self.fSalvarDados()

            print('Documento excluído com sucesso')

        except IndexError:
            print("Nenhum item selecionado para exclusão")
        except Exception as e:
            print(f'Erro ao excluir Documentos: {e}')
    #--------------------------------------------------------------------------------------------------------------
    def excluirTodosDocumentos(self):
        try:
            # Mostrar uma mensagem de confirmação antes de excluir todos os documentos
            if not messagebox.askyesno("Confirmação de Exclusão", "Deseja realmente excluir todos os documentos?"):
                print("Operação de exclusão cancelada.")
                return

            # Limpar os dados carregados e a TreeView
            self.treeMedias.delete(*self.treeMedias.get_children())
            self.dados_carregados.clear()

            # Verificar se há colunas definidas e garantir que o arquivo tenha as colunas mesmo sem dados
            if not self.dados_carregados:
                df = pd.DataFrame(columns=self.dadosColunas)  # Criar um DataFrame vazio com as colunas
            else:
                df = pd.DataFrame(data=self.dados_carregados, columns=self.dadosColunas)

            # Salvar o DataFrame, mesmo que esteja vazio, para garantir que a planilha seja salva com as colunas
            with pd.ExcelWriter('planilhaDocumentos.ods', engine='odf') as writer:
                df.to_excel(writer, sheet_name='Documentos', index=False)

            print('Todos os documentos foram excluídos e a planilha foi salva com sucesso.')

        except Exception as e:
            print(f'Erro ao excluir todos os documentos: {e}')

    #-----------------------------------Importa a Planilha desejada--------------------------------------
    def importar_planilha(self):
        try:
            # Abrir o arquivo de planilha através de um diálogo
            arquivo = filedialog.askopenfilename(defaultextension=".ods",
                                                 filetypes=[("ODS files", "*.ods"),
                                                            ("All files", "*.*")])
            if arquivo:
                # Carregar os dados da planilha
                dados = pd.read_excel(arquivo, engine='odf')

                # Limpar a TreeView para evitar duplicação de dados
                self.treeMedias.delete(*self.treeMedias.get_children())
                self.dados_carregados = []  # Limpar a lista de dados carregados

                # Inserir os dados da planilha como dicionários, verificando duplicação
                for i in range(len(dados)):
                    om = dados["OM"][i]
                    ndoc = str(dados["N_DOC"][i])
                    tdoc = str(dados["T_DOC"][i])
                    ddoc = pd.to_datetime(dados["D_DOC"][i], dayfirst=True).strftime('%d/%m/%Y') if pd.notna(
                    dados["D_DOC"][i]) else ''
                    nctr = dados["N_CONTR"][i]
                    assunto = dados["ASSUNTO"][i]
                    recebedor = dados["REC"][i]

                    # Carregar a data de entrada da planilha, sem substituir pela data atual
                    if "D_ENTR" in dados.columns and pd.notna(dados["D_ENTR"][i]):
                        dent = pd.to_datetime(dados["D_ENTR"][i], dayfirst=True).strftime('%d/%m/%Y')
                    else:
                        dent = ''  # Caso não haja uma data de entrada, deixá-la em branco

                    # Criar um dicionário com os dados do documento
                    documento = {
                        'OM': om,
                        'N_DOC': ndoc,
                        'T_DOC': tdoc,
                        'D_DOC': ddoc,
                        'N_CONTR': nctr,
                        'ASSUNTO': assunto,
                        'REC': recebedor,
                        'D_ENTR': dent
                    }

                    # Verificar se o documento já foi carregado, baseado no N_CONTR
                    if documento not in self.dados_carregados:
                        # Inserir os valores na TreeView
                        self.treeMedias.insert('', 'end', iid=self.iid,
                                               values=(om, ndoc, tdoc, ddoc, nctr, assunto, recebedor, dent))

                        # Adicionar o documento à lista de dados carregados
                        self.dados_carregados.append(documento)
                        self.iid += 1
                        self.id += 1

                print('Dados importados com sucesso')
            else:
                print('Operação de importação cancelada.')

        except Exception as e:
            print(f'Erro ao importar planilha: {e}')

    #------------------------Salva a Planilha em arquivo interno no computador------------------
    def salvarComo(self):
        try:
            # Abrir uma caixa de diálogo para o usuário escolher onde salvar a planilha
            arquivo = filedialog.asksaveasfilename(defaultextension=".ods",
                                                   filetypes=[("ODS files", "*.ods"),
                                                              ("All files", "*.*")])
            if arquivo:
                dados = []

                # Iterar sobre as linhas da TreeView e converter os valores em dicionários
                for line in self.treeMedias.get_children():
                    valores = self.treeMedias.item(line)['values']

                    # Criar um dicionário com base nas colunas e valores
                    doc_dict = {
                        'OM': valores[0],
                        'N_DOC': valores[1],
                        'T_DOC': valores[2],
                        'D_DOC': valores[3],
                        'N_CONTR': valores[4],
                        'ASSUNTO': valores[5],
                        'REC': valores[6],
                        'D_ENTR': valores[7]
                    }
                    dados.append(doc_dict)

                # Criar o DataFrame a partir da lista de dicionários
                df = pd.DataFrame(data=dados)

                # Salvar a planilha no local escolhido pelo usuário
                with pd.ExcelWriter(arquivo, engine='odf') as writer:
                    df.to_excel(writer, sheet_name='Documentos', index=False)

                print(f'Dados salvos em {arquivo}')
            else:
                print('Operação de salvamento cancelada.')
        except Exception as e:
            print(f'Não foi possível salvar os dados: {e}')

    #---------------------------------------------------------------------------------------------------------------
    #Essas funções trabalham juntas para permitir que o usuário navegue por grandes conjuntos de dados divididos em páginas na Treeview.
    #Exibir uma página específica de dados em uma Treeview
    def exibir_pagina(self, pagina=1, itens_por_pagina=50):
        # Limpa os itens atuais
        for item in self.treeMedias.get_children():
            self.treeMedias.delete(item)

        #Calcula o intervalo dos itens que devem ser exibidos na página atual:
        inicio = (pagina - 1) * itens_por_pagina
        fim = inicio + itens_por_pagina

        # Exibe os itens da página atual
        for i in range(inicio, min(fim, len(self.dados))):
            self.treeMedias.insert("", "end", values=self.dados[i])

        # Atualizar botões de navegação
        self.atualizar_navegacao(pagina, itens_por_pagina)
    #----------------------------------------------------------------------------------------------------------------
     #Atualizar a interface de navegação, como botões "Anterior" e "Próximo", de acordo com a página atual.
    def atualizar_navegacao(self, pagina, itens_por_pagina):
        total_paginas = (len(self.dados) + itens_por_pagina - 1) // itens_por_pagina
        # Lógica para atualizar os botões "Anterior" e "Próximo"

    #-----------------------------------------------------------------------------------------------------------------
    # Função principal de atualização das listas para as caixas box
    def atualizar_lista(self, widget, lista, event):
        texto = widget.get()
        if texto == "":
            widget['values'] = lista
        else:
            sugestoes = [item for item in lista if texto.lower() in item.lower()]
            widget['values'] = sugestoes
            if sugestoes:
                widget.current(0)
    #----------------------------------------------------------------------------------------------------------------
    # Funções para atualizações de cada caixa box de entrada
    def atualizar_sugestoes(self, event):
        self.atualizar_lista(self.txtO_M, self.dados, event)
    #----------------------------------------------------------------------------------------------------------------
    def atualizar_tipos(self, event):
        self.atualizar_lista(self.txtTDOC, self.tipo, event)
    #----------------------------------------------------------------------------------------------------------------
    def atualizar_recebedor(self, event):
        # Obter a entrada atual
        entrada = self.txtREC.get().strip()

        # Filtrar opções com base na entrada
        novas_opcoes = [nome for nome in self.recebedor if entrada.lower() in nome.lower()]

        # Atualizar o Combobox com as novas opções filtradas
        self.txtREC['values'] = novas_opcoes

        # Se houver novas opções, selecionar a primeira
        if novas_opcoes:
            self.txtREC.current(0)  # Seleciona o primeiro item da lista filtrada
        else:
            # Manter a entrada do usuário se não houver correspondência
            self.txtREC.set(entrada)

        # Verificar se a tecla pressionada foi "Enter"
        if event.keysym == 'Return':
            # Só adicionar se for um nome completo e não estiver na lista
            if entrada and entrada not in self.recebedor:
                self.recebedor.append(entrada)
                # Recarregar as opções no Combobox com o novo nome
                self.txtREC['values'] = self.recebedor
                print(f"Novo recebedor adicionado: {entrada}")

            # Manter o nome final no campo
            self.txtREC.set(entrada)

    #---------------------- Função para geração do código automático de controle---------------------------------------
    def carregar_numero_sequencial(self):
        """Carrega o número sequencial de um arquivo ou define como 1 se o arquivo não existir."""
        try:
            if os.path.exists('numero_sequencial.txt'):
                with open('numero_sequencial.txt', 'r') as f:
                    numero_sequencial = int(f.read().strip())
            else:
                numero_sequencial = 1
        except Exception as e:
            print(f"Erro ao carregar o número sequencial: {e}")
            numero_sequencial = 1

        self.numero_sequencial_var.set(str(numero_sequencial))
    #-----------------------------------------------------------------------------------------------------------------
    def salvar_numero_sequencial(self, numero_sequencial):
        """Salva o número sequencial em um arquivo."""
        try:
            with open('numero_sequencial.txt', 'w') as f:
                f.write(str(numero_sequencial))
        except Exception as e:
            print(f"Erro ao salvar o número sequencial: {e}")
    #-----------------------------------------------------------------------------------------------------------------
    def gerar_codigo(self, letra_inicial, numero_sequencial):
        ano_atual = datetime.datetime.now().year % 100  # Obtém os dois últimos dígitos do ano atual
        return f"{letra_inicial}{ano_atual:02d}{numero_sequencial:05d}"
    #----------------------------------------------------------------------------------------------------------------
    def atualizar_codigo(self, manual=False):
        letra = self.letra_inicial_var.get()

        numero_str = self.numero_sequencial_var.get()

        if numero_str.isdigit():  # Verifica se o valor é numérico e não vazio
            numero = int(numero_str)
        else:
            numero = 1  # Define um valor padrão, ou exiba uma mensagem de erro, se necessário

        if not manual:
            # Incrementa o número sequencial automaticamente se não for uma modificação manual
            numero += 1
            self.numero_sequencial_var.set(str(numero))
            self.salvar_numero_sequencial(numero)  # Salva o novo número sequencial

        codigo = self.gerar_codigo(letra, numero)
        self.txtNCTR.delete(0, tk.END)
        self.txtNCTR.insert(0, codigo)

    def on_closing(self):
        print("Fechando o AppBravo...")
        self.win.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = AppBravo(root)
    root.mainloop()
