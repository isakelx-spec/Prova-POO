import os
import tkinter as tk
from main import abrir_sistema_pedidos

janela_inicio = tk.Tk()
janela_inicio.title("Bem-vindo — Doce Encanto")
janela_inicio.geometry("900x540")
janela_inicio.minsize(750, 460)  # Tamanho mínimo para o layout não quebrar
janela_inicio.configure(bg="#FFF5F7")

# Configura a janela principal para dividir em 2 colunas proporcionais (50% / 50%)
janela_inicio.grid_columnconfigure(0, weight=1, uniform="grupo")
janela_inicio.grid_columnconfigure(1, weight=1, uniform="grupo")
janela_inicio.grid_rowconfigure(0, weight=1)

# --- LADO ESQUERDO: FOTO DA DOCERIA ---
frame_foto = tk.Frame(janela_inicio, bg="#FCE4EC")
frame_foto.grid(row=0, column=0, sticky="nsew")  # 'nsew' estica em todas as direções

caminho_foto = os.path.join(os.path.dirname(__file__), "img", "capa.png")

try:
    img_doceria = tk.PhotoImage(file=caminho_foto)
    janela_inicio.img_salva = img_doceria
    label_foto = tk.Label(frame_foto, image=img_doceria, bg="#FCE4EC")
    label_foto.place(relx=0.5, rely=0.5, anchor="center")
except tk.TclError:
    tk.Label(
        frame_foto,
        text="🍰\nimg/capa.png",
        font=("Arial", 14, "bold"),
        bg="#FCE4EC",
        fg="#880E4F",
        justify="center",
    ).place(relx=0.5, rely=0.5, anchor="center")

# --- LADO DIREITO: CARTÃO DE BOAS-VINDAS ---
frame_direito = tk.Frame(janela_inicio, bg="#FFF5F7")
frame_direito.grid(row=0, column=1, sticky="nsew")

# O cartão continua centralizado automaticamente mesmo se a janela mudar de tamanho
card = tk.Frame(
    frame_direito,
    bg="white",
    highlightbackground="#F8BBD0",
    highlightthickness=2,
    padx=35,
    pady=35,
)
card.place(relx=0.5, rely=0.5, anchor="center")

# Badge / Selo superior
tk.Label(
    card,
    text="CONFEITARIA ARTESANAL",
    font=("Arial", 10, "bold"),
    bg="#FCE4EC",
    fg="#AD1457",
    padx=14,
    pady=6,
).pack(pady=(0, 15))

# Título principal
tk.Label(
    card,
    text="Doce Encanto",
    font=("Georgia", 26, "bold"),
    bg="white",
    fg="#880E4F",
).pack(pady=(0, 12))

# Linha divisória decorativa
tk.Frame(card, bg="#F48FB1", height=2, width=220).pack(pady=(0, 18))

# Subtítulo
tk.Label(
    card,
    text="Sabores únicos feitos com carinho.\nInicie o sistema para registrar pedidos\nou consultar nosso cardápio.",
    font=("Arial", 11),
    bg="white",
    fg="#5D4037",
    justify="center",
).pack(pady=(0, 25))

# Botão Principal
btn_entrar = tk.Button(
    card,
    text="Faça o seu pedido ➔",
    font=("Arial", 11, "bold"),
    bg="#D81B60",
    fg="white",
    activebackground="#AD1457",
    activeforeground="white",
    width=24,
    pady=8,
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
    text="Fechar Doce Encanto",
    font=("Arial", 10, "bold"),
    bg="white",
    fg="#880E4F",
    activebackground="#FCE4EC",
    width=24,
    pady=6,
    bd=0,
    cursor="hand2",
    command=janela_inicio.destroy,
)
btn_sair.pack(pady=(2, 0))
btn_sair.bind("<Enter>", lambda e: btn_sair.config(bg="#FCE4EC"))
btn_sair.bind("<Leave>", lambda e: btn_sair.config(bg="white"))

janela_inicio.mainloop()
