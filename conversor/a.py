import tkinter as tk

# Cria a janela principal
janela = tk.Tk()
janela.title("Minha Primeira Tela")
janela.geometry("300x200")

# Adiciona um texto (Label)
texto = tk.Label(janela, text="Olá, Python!", font=("Arial", 14))
texto.pack(pady=20)

# Adiciona um botão
botao = tk.Button(janela, text="Clique Aqui", command=lambda: print("Botão pressionado!"))
botao.pack()

# Mantém a janela aberta
janela.mainloop()