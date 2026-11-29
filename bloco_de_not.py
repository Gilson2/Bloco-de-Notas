import json
import os
import tkinter as tk
from tkinter import filedialog, messagebox


arquivo = 'blocodenots.txt'

if not os.path.exists(arquivo):
    print("Arquivo não encontrado")

conteudo = "Arquivo base"

def main():
    print("Aplicação iniciada.")

    root = tk.Tk()
    root.title("Bloco de Notas")

    def salvar():
        texto = text_area.get("1.0", tk.END)
        with open(arquivo, "w") as file:
            file.write(texto)
        messagebox.showinfo("Salvar", "Arquivo salvo com sucesso!")

    def abrir():
        selecionar_arquivo = filedialog.askopenfilename(
            title="Abrir arquivo de Texto",
            filetypes=(("JSON files", "*.txt"), ("All files", "*.*"))
        )
        arquivo = selecionar_arquivo
        if os.path.exists(arquivo):
            with open(arquivo, "r") as file:
                conteudo = file.read()
                text_area.delete("1.0", tk.END)
                text_area.insert(tk.END, conteudo)
        else:
            messagebox.showerror("Erro", "Arquivo não encontrado!")

    text_area = tk.Text(root, wrap=tk.WORD)
    text_area.pack(expand=False, fill=tk.BOTH)
    #Botoês:
    menu_bar = tk.Menu(root)
    root.config(menu=menu_bar)

    arquivo_menu = tk.Menu(menu_bar, tearoff=0)
    menu_bar.add_cascade(label="Arquivo", menu=arquivo_menu)
    arquivo_menu.add_command(label="Salvar", command=salvar)
    arquivo_menu.add_command(label="Abrir", command=abrir)
    

    root.mainloop()

if __name__ == "__main__":
    main()

    