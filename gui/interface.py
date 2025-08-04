import tkinter as tk
from core.gerador import GeraSenha

# cores utilizadas
PRETO = "#000000"
VERDE_CLARO = "#00FF00"
BRANCO = "#FFFFFF"

# Alinhamentos
ALINHAMENTO_BOX_X = 180
ALINHAMENTO_BOX_Y = 10

class Interface: 
    def __init__(self):

        self.basicas = GeraSenha()

        self.janela = tk.Tk()
        self.janela.title("Fonte da segurança")
        self.janela.geometry("600x350")
        self.janela.resizable(False, False)
        self.janela.configure(bg=PRETO)

        self.label = tk.Label(self.janela, 
            text="Gerador de Senha", 
            font=("Monospace", 16), 
            bg=PRETO, 
            fg=BRANCO)

        self.label.pack(pady=20)

        self.labelEntrada = tk.Label(self.janela, 
            text="Digite o tamanho da senha",
            font=("Monospace", 10),
            bg=PRETO,
            fg=BRANCO)
        self.labelEntrada.pack(padx=180, pady=10, anchor="w")

        self.entrada = tk.Entry(self.janela, 
            font=("Monospace", 14), 
            bg=BRANCO, 
            fg=PRETO)
        self.entrada.pack(pady=10)
        
        self.maiusculas = tk.BooleanVar()
        self.box1 = tk.Checkbutton(self.janela, 
            text="Letras maiúsculas", 
            font="Monospace", 
            variable=self.maiusculas, 
            onvalue=True, 
            offvalue=False, 
            bg=PRETO, 
            fg=BRANCO, 
            selectcolor=PRETO)

        self.box1.pack(padx=ALINHAMENTO_BOX_X, 
            pady=ALINHAMENTO_BOX_Y, 
            anchor="w")

        self.digitos = tk.BooleanVar()
        self.box2 = tk.Checkbutton(self.janela, 
            text="Números", 
            font="Monospace", 
            variable=self.digitos, 
            onvalue=True, 
            offvalue=False, 
            bg=PRETO, 
            fg=BRANCO, 
            selectcolor=PRETO)

        self.box2.pack(padx=ALINHAMENTO_BOX_X, 
            pady=ALINHAMENTO_BOX_Y, 
            anchor="w")

        self.especiais = tk.BooleanVar()
        self.box3 = tk.Checkbutton(self.janela, 
            text="Caracteres especiais", 
            font="Monospace", 
            variable=self.especiais, 
            onvalue=True, 
            offvalue=False, 
            bg=PRETO, 
            fg=BRANCO, 
            selectcolor=PRETO)
        self.box3.pack(padx=ALINHAMENTO_BOX_X, pady=ALINHAMENTO_BOX_Y, anchor="w")

        self.button = tk.Button(self.janela, 
            text='Gerar Senha', 
            command=self.gerar_senha,
            bg=BRANCO,
            fg=PRETO)
        self.button.pack(pady=10)

        self.janela.mainloop()
    
    def gerar_senha(self):
            print("botao clicando")
            try:
                tamanho = int(self.entrada.get())
            except ValueError:
                self.mostrar_resultado("Digite um número válido!")
                return 
            
            gerador = GeraSenha()
            senha = self.basicas.gera_senha(
                tamanho,
                maiusculas=self.maiusculas.get(),
                digitos=self.digitos.get(),
                especiais=self.especiais.get()
            )

            self.mostrar_resultado(senha)

    def mostrar_resultado(self, senha):
        if hasattr(self, 'resultado_label'):
            self.resultado_label.config(text=senha)
        else:
            self.resultado_label = tk.Label(self.janela, 
                text=senha,
                font=("Monospace", 14),
                fg=VERDE_CLARO,
                bg=PRETO
            )
            self.resultado_label.pack(pady=10)
