import tkinter as tk

# Cria a janela principal
janela = tk.Tk()
janela.title("Bem-vindos!")
janela.geometry("450x250")

# Título
titulo = tk.Label(
    janela,
    text="Bem-vindos à disciplina de PPO!",
    font=("Arial", 18, "bold")
)
titulo.pack(pady=20)

# Mensagem
mensagem = tk.Label(
    janela,
    text="Tenha um excelente semestre!",
    font=("Arial", 14),
    justify="center"
)
mensagem.pack(pady=10)

# Botão para fechar
botao = tk.Button(
    janela,
    text="Começar!",
    font=("Arial", 12),
    command=janela.destroy
)
botao.pack(pady=20)

# Inicia a interface gráfica
janela.mainloop()