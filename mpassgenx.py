#!/usr/bin/env python3
import tkinter as tk
from pathlib import Path
import random
import secrets
import string

# Paleta de cores Matrix
COR_FUNDO = "#0D0208"
COR_FUNDO_INPUT = "#001405"
COR_VERDE = "#00FF41"
COR_VERDE_ESCURO = "#003B00"
COR_VERDE_RASTRO = "#006B1B"
COR_BRANCO_VERDE = "#CCFFDA"
FONTE_TERMINAL = ("Courier", 11, "bold")

LARGURA = 460
ALTURA = 300
CARACTERES_SENHA = string.ascii_letters + string.digits + "!@#$%&*?"
SIMBOLOS_CHUVA = "01アイウエオカキクケコサシスセソタチツテト#$%&*+"

animacao_senha_id = None


def mostrar_alerta(titulo, mensagem):
    alerta = tk.Toplevel(janela)
    alerta.title(titulo)
    alerta.configure(bg=COR_FUNDO)
    alerta.resizable(False, False)
    alerta.transient(janela)
    alerta.grab_set()

    moldura = tk.Frame(
        alerta,
        bg=COR_FUNDO,
        highlightbackground=COR_VERDE,
        highlightthickness=1,
        padx=18,
        pady=14,
    )
    moldura.pack(padx=10, pady=10, fill="both", expand=True)

    tk.Label(
        moldura,
        text=f"[ {titulo} ]",
        font=FONTE_TERMINAL,
        bg=COR_FUNDO,
        fg=COR_VERDE,
    ).pack(pady=(0, 8))

    tk.Label(
        moldura,
        text=f"> {mensagem}",
        font=("Courier", 10),
        bg=COR_FUNDO,
        fg=COR_BRANCO_VERDE,
        wraplength=300,
        justify="center",
    ).pack(pady=(0, 12))

    botao_ok = tk.Button(
        moldura,
        text="[ OK ]",
        command=alerta.destroy,
        font=("Courier", 10, "bold"),
        bg=COR_VERDE_ESCURO,
        fg=COR_VERDE,
        activebackground=COR_VERDE,
        activeforeground=COR_FUNDO,
        bd=1,
        relief="solid",
        cursor="hand2",
        width=10,
    )
    botao_ok.pack()
    botao_ok.focus_set()
    alerta.bind("<Return>", lambda _event: alerta.destroy())
    alerta.bind("<Escape>", lambda _event: alerta.destroy())

    alerta.update_idletasks()
    pos_x = janela.winfo_x() + (janela.winfo_width() - alerta.winfo_width()) // 2
    pos_y = janela.winfo_y() + (janela.winfo_height() - alerta.winfo_height()) // 2
    alerta.geometry(f"+{pos_x}+{pos_y}")
    janela.wait_window(alerta)


class ChuvaMatrix:
    def __init__(self, canvas, largura, altura):
        self.canvas = canvas
        self.largura = largura
        self.altura = altura
        self.passo_x = 18
        self.passo_y = 16
        self.colunas = largura // self.passo_x
        self.linhas_rastro = 6
        self.gotas = []

        for col in range(self.colunas):
            x = col * self.passo_x + 9
            y_inicial = random.randint(-altura, 0)
            velocidade = random.randint(8, 16)
            itens = []

            for i in range(self.linhas_rastro):
                cor = COR_BRANCO_VERDE if i == 0 else (
                    COR_VERDE if i == 1 else COR_VERDE_RASTRO
                )
                item = canvas.create_text(
                    x,
                    y_inicial - (i * self.passo_y),
                    text=random.choice(SIMBOLOS_CHUVA),
                    fill=cor,
                    font=("Courier", 10, "bold"),
                )
                itens.append(item)

            self.gotas.append({"x": x, "y": y_inicial, "vel": velocidade, "itens": itens})

    def atualizar(self):
        for gota in self.gotas:
            gota["y"] += gota["vel"]
            if gota["y"] - (self.linhas_rastro * self.passo_y) > self.altura:
                gota["y"] = random.randint(-80, -10)
                gota["vel"] = random.randint(8, 16)

            for i, item in enumerate(gota["itens"]):
                pos_y = gota["y"] - (i * self.passo_y)
                self.canvas.coords(item, gota["x"], pos_y)
                if i == 0 or random.random() < 0.15:
                    self.canvas.itemconfig(item, text=random.choice(SIMBOLOS_CHUVA))

        self.canvas.after(80, self.atualizar)


def animar_quebra_senha(senha_final, travados=0, ciclo=0):
    global animacao_senha_id

    if travados >= len(senha_final):
        entrada_resultado.delete(0, tk.END)
        entrada_resultado.insert(0, senha_final)
        rotulo_status.config(text="> CHAVE CRIPTOGRÁFICA DESCRIPTOGRAFADA_")
        animacao_senha_id = None
        return

    parte_fixa = senha_final[:travados]
    parte_embaralhada = "".join(
        random.choice(CARACTERES_SENHA) for _ in range(len(senha_final) - travados)
    )

    entrada_resultado.delete(0, tk.END)
    entrada_resultado.insert(0, parte_fixa + parte_embaralhada)

    # A cada 2 ciclos, trava mais um caractere real da senha
    if ciclo >= 1:
        travados += 1
        ciclo = 0
    else:
        ciclo += 1

    animacao_senha_id = janela.after(
        35, animar_quebra_senha, senha_final, travados, ciclo
    )


def gerar_senha():
    global animacao_senha_id

    try:
        tamanho = int(entrada_tamanho.get())
        if tamanho < 4 or tamanho > 64:
            mostrar_alerta("ACESSO NEGADO", "Escolha um tamanho entre 4 e 64 caracteres.")
            return
    except ValueError:
        mostrar_alerta("ERRO DE SISTEMA", "Entrada inválida. Digite apenas números.")
        return

    # Cancela uma animação anterior se você clicar rápido de novo
    if animacao_senha_id is not None:
        janela.after_cancel(animacao_senha_id)

    senha_final = "".join(secrets.choice(CARACTERES_SENHA) for _ in range(tamanho))
    rotulo_status.config(text="> QUEBRANDO CIFRA...")
    animar_quebra_senha(senha_final)


def copiar_senha():
    senha = entrada_resultado.get()
    if senha:
        janela.clipboard_clear()
        janela.clipboard_append(senha)
        rotulo_status.config(text="> COPIADO PARA A MEMÓRIA_")


janela = tk.Tk(className="mpassgenx")
janela.title("MATRIX // PASS_GEN v2.0")
janela.geometry(f"{LARGURA}x{ALTURA}")
janela.resizable(False, False)
janela.configure(bg=COR_FUNDO)

caminho_icone = Path.home() / ".local/share/icons/mpassgenx.png"
if caminho_icone.exists():
    icone_janela = tk.PhotoImage(file=str(caminho_icone))
    janela.iconphoto(True, icone_janela)

# Canvas ocupando toda a janela para desenhar a chuva no fundo
canvas = tk.Canvas(
    janela,
    width=LARGURA,
    height=ALTURA,
    bg=COR_FUNDO,
    highlightthickness=0,
)
canvas.place(x=0, y=0)

chuva = ChuvaMatrix(canvas, LARGURA, ALTURA)
chuva.atualizar()

# Painel central sobreposto à chuva
painel = tk.Frame(
    janela,
    bg=COR_FUNDO,
    highlightbackground=COR_VERDE_ESCURO,
    highlightthickness=1,
    padx=18,
    pady=12,
)
painel.place(relx=0.5, rely=0.5, anchor="center")

rotulo_titulo = tk.Label(
    painel,
    text="[ MATRIX KEY GENERATOR ]",
    font=("Courier", 13, "bold"),
    bg=COR_FUNDO,
    fg=COR_VERDE,
)
rotulo_titulo.pack(pady=(0, 8))

rotulo_tamanho = tk.Label(
    painel,
    text="> COMPRIMENTO DA CHAVE (4-64):",
    font=("Courier", 10),
    bg=COR_FUNDO,
    fg=COR_VERDE,
)
rotulo_tamanho.pack()

entrada_tamanho = tk.Entry(
    painel,
    width=8,
    font=FONTE_TERMINAL,
    justify="center",
    bg=COR_FUNDO_INPUT,
    fg=COR_VERDE,
    insertbackground=COR_VERDE,
    highlightthickness=1,
    highlightbackground=COR_VERDE_ESCURO,
    highlightcolor=COR_VERDE,
    relief="flat",
)
entrada_tamanho.insert(0, "16")
entrada_tamanho.pack(pady=5)

botao_gerar = tk.Button(
    painel,
    text="[ GERAR SENHA ]",
    command=gerar_senha,
    font=FONTE_TERMINAL,
    bg=COR_VERDE_ESCURO,
    fg=COR_VERDE,
    activebackground=COR_VERDE,
    activeforeground=COR_FUNDO,
    bd=1,
    relief="solid",
    cursor="hand2",
)
botao_gerar.pack(pady=6)

entrada_resultado = tk.Entry(
    painel,
    width=32,
    font=("Courier", 11, "bold"),
    justify="center",
    bg=COR_FUNDO_INPUT,
    fg=COR_VERDE,
    insertbackground=COR_VERDE,
    highlightthickness=1,
    highlightbackground=COR_VERDE,
    relief="flat",
)
entrada_resultado.pack(pady=6)

botao_copiar = tk.Button(
    painel,
    text="[ COPIAR CHAVE ]",
    command=copiar_senha,
    font=("Courier", 10, "bold"),
    bg=COR_FUNDO,
    fg=COR_VERDE,
    activebackground=COR_VERDE,
    activeforeground=COR_FUNDO,
    bd=1,
    relief="solid",
    cursor="hand2",
)
botao_copiar.pack(pady=4)

rotulo_status = tk.Label(
    painel,
    text="> AGUARDANDO COMANDO_",
    font=("Courier", 9),
    bg=COR_FUNDO,
    fg=COR_VERDE,
)
rotulo_status.pack(pady=(6, 0))
# Atalhos de teclado mpassgenx
def ajustar_tamanho(delta):
    try:
        atual = int(entrada_tamanho.get())
    except ValueError:
        atual = 16
    novo = max(4, min(64, atual + delta))
    entrada_tamanho.delete(0, tk.END)
    entrada_tamanho.insert(0, str(novo))
    return "break"

def focar_tamanho(_event=None):
    entrada_tamanho.focus_force()
    entrada_tamanho.select_range(0, tk.END)
    entrada_tamanho.icursor(tk.END)
    return "break"

def acao_enter(event):
    if event.widget.winfo_toplevel() is not janela:
        return None
    if event.widget is botao_copiar:
        copiar_senha()
    else:
        gerar_senha()
    return "break"

def acao_copiar(event):
    if event.widget.winfo_toplevel() is not janela:
        return None
    if isinstance(event.widget, tk.Entry) and event.widget.selection_present():
        return None
    copiar_senha()
    return "break"

def acao_esc(event):
    if event.widget.winfo_toplevel() is not janela:
        return None
    janela.destroy()
    return "break"

for botao in (botao_gerar, botao_copiar):
    botao.configure(
        highlightthickness=1,
        highlightbackground=COR_VERDE_ESCURO,
        highlightcolor=COR_BRANCO_VERDE,
        takefocus=True,
    )

janela.bind_all("<Return>", acao_enter)
janela.bind_all("<KP_Enter>", acao_enter)
janela.bind_all("<Control-c>", acao_copiar)
janela.bind_all("<Control-C>", acao_copiar)
janela.bind_all("<Control-l>", focar_tamanho)
janela.bind_all("<Control-L>", focar_tamanho)
janela.bind_all("<Escape>", acao_esc)

entrada_tamanho.bind("<Up>", lambda _event: ajustar_tamanho(1))
entrada_tamanho.bind("<Down>", lambda _event: ajustar_tamanho(-1))

janela.after(100, focar_tamanho)

janela.mainloop()
