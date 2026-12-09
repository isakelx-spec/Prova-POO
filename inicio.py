import os
import tkinter as tk
from main import abrir_sistema_pedidos

janela_inicio = tk.Tk()
janela_inicio.title("Bem-vindo — Doce Encanto")
janela_inicio.geometry("820x500")
janela_inicio.configure(bg="#FFF5F7")
janela_inicio.resizable(False, False)

# --- LADO ESQUERDO: FOTO DA DOCERIA ---
frame_foto = tk.Frame(janela_inicio, width=410, height=500, bg="#FCE4EC")
frame_foto.pack(side="left", fill="both")
frame_foto.pack_propagate(False)  # Mantém o tamanho fixo da metade da tela

caminho_foto = os.path.join(os.path.dirname(__file__), "img", "doceria.png")

try:
    # Carrega a imagem (ajuste o subsample se a foto ficar muito grande)
    img_doceria = tk.PhotoImage(file=caminho_foto)
    janela_inicio.img_salva = img_doceria  # Evita que a imagem suma da memória

    label_foto = tk.Label(frame_foto, image=img_doceria, bg="#FCE4EC")
    label_foto.place(relx=0.5, rely=0.5, anchor="center")
except tk.TclError:
    # Visual alternativo caso ainda não tenha colocado 'img/doceria.png'
    tk.Label(
        frame_foto,
        text="🍰\nimg/doceria.png",
        font=("Arial", 13, "bold"),
        bg="#FCE4EC",
        fg="#880E4F",
        justify="center",
    ).place(relx=0.5, rely=0.5, anchor="center")

# --- LADO DIREITO: CARTÃO DE BOAS-VINDAS ---
frame_direito = tk.Frame(janela_inicio, width=410, height=500, bg="#FFF5F7")
frame_direito.pack(side="right", fill="both", expand=True)

# Cartão branco com borda suave
card = tk.Frame(
    frame_direito,
    bg="white",
    highlightbackground="#F8BBD0",
    highlightthickness=2,
    padx=30,
    pady=35,
)
card.place(relx=0.5, rely=0.5, anchor="center")

# Badge / Selo superior
tk.Label(
    card,
    text=" CONFEITARIA ARTESANAL ",
    font=("Arial", 8, "bold"),
    bg="#FCE4EC",
    fg="#AD1457",
    padx=10,
    pady=4,
).pack(pady=(0, 12))

# Título principal
tk.Label(
    card,
    text="Doce Encanto",
    font=("Georgia", 24, "bold"),
    bg="white",
    fg="#880E4F",
).pack(pady=(0, 8))

# Linha divisória decorativa
tk.Frame(card, bg="#F48FB1", height=2, width=80).pack(pady=(0, 15))

# Subtítulo
tk.Label(
    card,
    text="Sabores únicos feitos com carinho.\nInicie o sistema para registrar pedidos\nou consultar nosso cardápio.",
    font=("Arial", 10),
    bg="white",
    fg="#5D4037",
    justify="center",
).pack(pady=(0, 25))

# Botão Principal (com efeito hover ao passar o mouse)
btn_entrar = tk.Button(
    card,
    text="Faça o seu pedido ➔",
    font=("Arial", 11, "bold"),
    bg="#D81B60",
    fg="white",
    activebackground="#AD1457",
    activeforeground="white",
    width=22,
    height=2,
    bd=0,
    cursor="hand2",
    command=lambda: abrir_sistema_pedidos(janela_inicio),
)
btn_entrar.pack(pady=(0, 10))

btn_entrar.bind("<Enter>", lambda e: btn_entrar.config(bg="#AD1457"))
btn_entrar.bind("<Leave>", lambda e: btn_entrar.config(bg="#D81B60"))

# Botão Secundário (Sair)
btn_sair = tk.Button(
    card,
    text="Fechar doceria Doce Encanto",
    font=("Arial", 9, "bold"),
    bg="white",
    fg="#880E4F",
    activebackground="#FCE4EC",
    width=22,
    height=1,
    bd=0,
    cursor="hand2",
    command=janela_inicio.destroy,
)
btn_sair.pack(pady=(5, 0))

btn_sair.bind("<Enter>", lambda e: btn_sair.config(bg="#FCE4EC"))
btn_sair.bind("<Leave>", lambda e: btn_sair.config(bg="white"))

janela_inicio.mainloop()
