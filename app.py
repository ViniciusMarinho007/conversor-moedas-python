# ======================================================
# IMPORTAÇÕES
# ======================================================
import tkinter as tk
from tkinter import ttk, messagebox
import requests


# ======================================================
#  TEMAS (LIGHT / DARK) 
# ======================================================
LIGHT = {
    "bg": "#FFD700",
    "text": "#000000",
    "button": "#000000",
    "button_text": "#FFFFFF",
    "entry": "#FFFFFF"
}

DARK = {
    "bg": "#121212",
    "text": "#FFFFFF",
    "button": "#1F1F1F",
    "button_text": "#FFFFFF",
    "entry": "#2A2A2A"
}

# Tema inicial
tema_atual = LIGHT


# ======================================================
#  LÓGICA DA API
# ======================================================
def converter_moeda(origem, destino, valor):
    url = f"https://api.frankfurter.app/latest?from={origem}&to={destino}"
    dados = requests.get(url).json()
    cotacao = dados["rates"][destino]
    return valor * cotacao


# ======================================================
# FUNÇÕES DE TEMA (DARK MODE)
# ======================================================
def aplicar_tema(tema):
    janela.configure(bg=tema["bg"])
    titulo.config(bg=tema["bg"], fg=tema["text"])
    resultado.config(bg=tema["bg"], fg=tema["text"])

    btn_converter.config(bg=tema["button"], fg=tema["button_text"])
    btn_tema.config(bg=tema["button"], fg=tema["button_text"])

    entry_valor.config(bg=tema["entry"], fg=tema["text"])


def trocar_tema():
    global tema_atual
    tema_atual = DARK if tema_atual == LIGHT else LIGHT
    aplicar_tema(tema_atual)


# ======================================================
# AÇÃO DO BOTÃO
# ======================================================
def converter():
    origem = combo_origem.get()
    destino = combo_destino.get()

    try:
        valor = float(entry_valor.get())
    except:
        messagebox.showerror("Erro", "Digite um valor válido")
        return

    try:
        convertido = converter_moeda(origem, destino, valor)
        resultado.config(
            text=f"{valor} {origem} = {convertido:.2f} {destino}"
        )
    except:
        messagebox.showerror("Erro", "Erro ao obter cotação 😢")


# ======================================================
#  INTERFACE 
# ======================================================
janela = tk.Tk()
janela.title("Conversor de Moedas")
janela.geometry("420x420")
janela.resizable(False, False)

# ---------- TÍTULO ----------
titulo = tk.Label(
    janela,
    text="CONVERSOR DE MOEDAS",
    font=("Segoe UI", 18, "bold")
)
titulo.pack(pady=20)

# ---------- CAMPOS ----------
frame = tk.Frame(janela)
frame.pack(pady=10)

tk.Label(frame, text="Moeda de origem").pack()
combo_origem = ttk.Combobox(
    frame,
    values=["USD", "BRL", "EUR", "GBP", "JPY"],
    state="readonly"
)
combo_origem.set("USD")
combo_origem.pack(pady=5)

tk.Label(frame, text="Moeda de destino").pack()
combo_destino = ttk.Combobox(
    frame,
    values=["BRL", "USD", "EUR", "GBP", "JPY"],
    state="readonly"
)
combo_destino.set("BRL")
combo_destino.pack(pady=5)

tk.Label(frame, text="Valor").pack()
entry_valor = tk.Entry(frame, justify="center", font=("Segoe UI", 11))
entry_valor.pack(pady=5)

# ---------- BOTÕES ----------
btn_converter = tk.Button(
    janela,
    text="CONVERTER",
    font=("Segoe UI", 11, "bold"),
    width=20,
    height=2,
    bd=0,
    command=converter
)
btn_converter.pack(pady=15)

btn_tema = tk.Button(
    janela,
    text="🌙 / ☀️",
    font=("Segoe UI", 10, "bold"),
    width=10,
    bd=0,
    command=trocar_tema
)
btn_tema.pack()

# ---------- RESULTADO ----------
resultado = tk.Label(
    janela,
    text="",
    font=("Segoe UI", 13, "bold")
)
resultado.pack(pady=15)


# ======================================================
#  APLICA TEMA INICIAL 
# ======================================================
aplicar_tema(tema_atual)
janela.mainloop()
