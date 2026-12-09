import tkinter as tk
from tkinter import ttk
from dados import CARDAPIO, IMAGENS_CARDAPIO


def abrir_cardapio_visual(janela_pai):
    janela_cardapio = tk.Toplevel(janela_pai)
    janela_cardapio.title("Cardápio Visual — Doce Encanto")
    janela_cardapio.geometry("480x500")
    janela_cardapio.configure(bg="#FFF5F7")
    janela_cardapio.imagens_salvas = []

    tk.Label(
        janela_cardapio,
        text="📸 Nosso Cardápio",
        font=("Arial", 19, "bold"),
        bg="#FFF5F7",
        fg="#880E4F",
    ).pack(pady=19)

    container = tk.Frame(janela_cardapio, bg="#FFF5F7")
    container.pack(fill="both", expand=True)

    canvas = tk.Canvas(container, bg="#FFF5F7", highlightthickness=0)
    scrollbar = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)
    frame_rolavel = tk.Frame(canvas, bg="#FFF5F7")

    frame_rolavel.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all")),
    )

    janela_canvas = canvas.create_window(
        (0, 0), window=frame_rolavel, anchor="nw"
    )
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.bind(
        "<Configure>",
        lambda e: canvas.itemconfig(janela_canvas, width=e.width),
    )

    def rolar_mouse(event):
        canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    canvas.bind_all("<MouseWheel>", rolar_mouse)

    janela_cardapio.protocol(
        "WM_DELETE_WINDOW",
        lambda: (canvas.unbind_all("<MouseWheel>"), janela_cardapio.destroy()),
    )

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    for nome, preco in CARDAPIO.items():
        card = tk.Frame(frame_rolavel, bg="white", bd=1, relief="solid")
        card.pack(fill="x", padx=20, pady=5)

        arquivo_img = IMAGENS_CARDAPIO.get(nome, "")
        try:
            img = tk.PhotoImage(file=arquivo_img).subsample(3, 3)
            janela_cardapio.imagens_salvas.append(img)
            tk.Label(card, image=img, bg="white").pack(
                side="left", padx=10, pady=5
            )
        except tk.TclError:
            tk.Label(
                card,
                text="[Sem foto]",
                width=10,
                height=3,
                bg="#FCE4EC",
                fg="#880E4F",
                font=("Arial", 8),
            ).pack(side="left", padx=10, pady=5)

        tk.Label(
            card,
            text=f"{nome}\nR$ {preco:.2f}",
            font=("Arial", 10, "bold"),
            bg="white",
            fg="#4A148C",
            justify="left",
        ).pack(side="left", padx=10)

    botao_fechar = tk.Button(
        janela_cardapio,
        text="✕",
        font=("Arial", 16, "bold"),
        bg="#FFF5F7",
        fg="#880E4F",
        bd=0,
        cursor="hand2",
        command=lambda: (
            canvas.unbind_all("<MouseWheel>"),
            janela_cardapio.destroy(),
        ),
    )
    botao_fechar.place(relx=0.95, rely=0.02, anchor="ne")


