import tkinter as tk
from tkinter import messagebox, ttk
from cardapio import abrir_cardapio_visual
from dados import CARDAPIO, Pedido


def abrir_sistema_pedidos(janela_inicio):
    janela_inicio.withdraw()

    pedido = Pedido()

    janela = tk.Toplevel(janela_inicio)
    janela.title("Doce Encanto — Sistema de Pedidos")
    janela.geometry("420x510")
    janela.configure(bg="#FFF5F7")

    janela.protocol("WM_DELETE_WINDOW", janela_inicio.destroy)

    # --- FUNÇÃO PARA VOLTAR À TELA INICIAL ---
    def voltar_inicio():
        janela.destroy()
        janela_inicio.deiconify()

    # --- BOTÃO SETA PARA VOLTAR ---
    tk.Button(
        janela,
        text="←",
        font=("Arial", 16, "bold"),
        bg="#FFF5F7",
        fg="#880E4F",
        bd=0,
        cursor="hand2",
        command=voltar_inicio,
    ).place(x=12, y=10)

    def atualizar_lista():
        lista_pedido.delete(0, tk.END)
        for item, qtd, subtotal in pedido.listar_itens():
            lista_pedido.insert(tk.END, f"{qtd}x {item} — R$ {subtotal:.2f}")
        label_total.config(text=f"Total: R$ {pedido.calcular_total():.2f}")

    def adicionar_item():
        doce = combo_doces.get()
        if not doce:
            messagebox.showwarning("Aviso", "Selecione um doce do cardápio.")
            return
        try:
            qtd = int(spin_qtd.get())
            if qtd <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Erro", "Informe uma quantidade válida.")
            return
        preco = CARDAPIO[doce]
        pedido.adicionar_item(doce, preco, qtd)
        atualizar_lista()

    def finalizar_pedido():
        if not pedido.listar_itens():
            messagebox.showinfo(
                "Pedido vazio", "Adicione itens antes de finalizar."
            )
            return
        cliente = entry_cliente.get().strip() or "Cliente"
        total = pedido.calcular_total()
        messagebox.showinfo(
            "Pedido Confirmado!",
            f"Obrigado, {cliente}!\nSeu pedido totalizou R$ {total:.2f} e já está sendo preparado.",
        )
        pedido.limpar_pedido()
        entry_cliente.delete(0, tk.END)
        atualizar_lista()

    tk.Label(
        janela,
        text="🧁 Doceria Doce Encanto",
        font=("Arial", 16, "bold"),
        bg="#FFF5F7",
        fg="#880E4F",
    ).pack(pady=(12, 4))

    tk.Button(
        janela,
        text="📖 Ver Cardápio com Fotos",
        bg="#880E4F",
        fg="white",
        font=("Arial", 9, "bold"),
        command=lambda: abrir_cardapio_visual(janela),
    ).pack(pady=(0, 8))

    frame_cliente = tk.Frame(janela, bg="#FFF5F7")
    frame_cliente.pack(fill="x", padx=20, pady=5)
    tk.Label(
        frame_cliente, text="Cliente:", bg="#FFF5F7", font=("Arial", 10, "bold")
    ).pack(side="left")
    entry_cliente = tk.Entry(frame_cliente, font=("Arial", 10))
    entry_cliente.pack(side="left", fill="x", expand=True, padx=(8, 0))

    frame_selecao = tk.Frame(janela, bg="#FFF5F7")
    frame_selecao.pack(fill="x", padx=20, pady=10)
    combo_doces = ttk.Combobox(
        frame_selecao,
        values=list(CARDAPIO.keys()),
        state="readonly",
        width=26,
    )
    combo_doces.set("Brigadeiro Gourmet (un)")
    combo_doces.pack(side="left")

    spin_qtd = tk.Spinbox(frame_selecao, from_=1, to=50, width=5)
    spin_qtd.pack(side="left", padx=8)

    tk.Button(
        frame_selecao,
        text="Adicionar",
        bg="#D81B60",
        fg="white",
        font=("Arial", 9, "bold"),
        command=adicionar_item,
    ).pack(side="left")

    tk.Label(
        janela, text="Resumo do Pedido:", bg="#FFF5F7", font=("Arial", 10, "bold")
    ).pack(anchor="w", padx=20, pady=(10, 2))
    lista_pedido = tk.Listbox(janela, height=10, font=("Arial", 10))
    lista_pedido.pack(fill="both", expand=True, padx=20)

    label_total = tk.Label(
        janela,
        text="Total: R$ 0.00",
        font=("Arial", 13, "bold"),
        bg="#FFF5F7",
        fg="#4A148C",
    )
    label_total.pack(pady=10)

    tk.Button(
        janela,
        text="Finalizar Pedido",
        bg="#2E7D32",
        fg="white",
        font=("Arial", 11, "bold"),
        height=2,
        command=finalizar_pedido,
    ).pack(fill="x", padx=20, pady=(0, 15))
