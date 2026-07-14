import tkinter as tk
from tkinter import scrolledtext

Janela = tk.Tk()
Janela.title("Bloco de Notas")
Janela.geometry("400x400")
Janela.configure(bg="White")

CaixaTexto = scrolledtext.ScrolledText(Janela, height=400, width=400)
CaixaTexto.pack(side=tk.TOP, expand=True, fill=tk.NONE)


Janela.mainloop()

