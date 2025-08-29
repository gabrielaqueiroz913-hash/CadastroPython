import customtkinter as ctk
from Cadastro import inserir_usuario, abrir_Usuarios, atualizar_usuario, excluir_usuario
import tkinter.ttk as ttk

ctk.set_appearance_mode("dark")
app = ctk.CTk()
app.title("Cadastro de Usuário")
app.geometry("400x300")

# Campos
label_nome = ctk.CTkLabel(app, text="Nome:")
label_nome.pack(pady=5)
campo_nome = ctk.CTkEntry(app, placeholder_text="Digite seu nome")
campo_nome.pack(pady=5)

label_cpf = ctk.CTkLabel(app, text="CPF:")
label_cpf.pack(pady=5)
campo_cpf = ctk.CTkEntry(app, placeholder_text="Digite seu CPF")
campo_cpf.pack(pady=5)

label_nac = ctk.CTkLabel(app, text="Nacionalidade:")
label_nac.pack(pady=5)
campo_nac = ctk.CTkEntry(app, placeholder_text="Digite sua nacionalidade")
campo_nac.pack(pady=5)

campo_senha = ctk.CTkEntry(app, placeholder_text="Digite sua senha", show="*")
campo_senha.pack(pady=5)

resultado_cadastro = ctk.CTkLabel(app, text="")
resultado_cadastro.pack(pady=5)


# Função cadastrar
def validar_cadastro():
    nome = campo_nome.get()
    cpf = campo_cpf.get()
    nac = campo_nac.get()
    senha = campo_senha.get()

    if nome and cpf and nac and senha:
        try:
            inserir_usuario(nome, cpf, nac, senha)
            resultado_cadastro.configure(text="Usuário cadastrado com sucesso!", text_color="green")
        except Exception as e:
            resultado_cadastro.configure(text=f"Erro: {e}", text_color="red")
    else:
        resultado_cadastro.configure(text="Preencha todos os campos!", text_color="red")


# Função mostrar usuários


def mostrar_usuarios():
    dados = abrir_Usuarios()
    usuarios = ctk.CTkToplevel(app)
    usuarios.title("Usuários")
    usuarios.geometry("500x300")

    if dados:
        # Criar tabela
        colunas = ("Nome", "CPF", "Nacionalidade")
        tree = ttk.Treeview(usuarios, columns=colunas, show="headings")
        
        # Definir cabeçalhos
        tree.heading("Nome", text="Nome")
        tree.heading("CPF", text="CPF")
        tree.heading("Nacionalidade", text="Nacionalidade")

        # Ajustar largura das colunas
        tree.column("Nome", width=150)
        tree.column("CPF", width=120)
        tree.column("Nacionalidade", width=120)

        # Inserir dados na tabela
        for usuario in dados:
            tree.insert("", "end", values=(usuario[0], usuario[1], usuario[2]))

        tree.pack(fill="both", expand=True, padx=10, pady=10)

    else:
        label_erro = ctk.CTkLabel(usuarios, text="Nenhum usuário encontrado ou erro na busca.")
        label_erro.pack(padx=10, pady=10)


# Função atualizar cadastro
def update_usuario():

    nome = campo_nome.get()
    cpf = campo_cpf.get()
    nac = campo_nac.get()
    senha = campo_senha.get()

    if nome and cpf and nac and senha:
        try:
            atualizar_usuario(nome, cpf, senha, nac)
            resultado_cadastro.configure(text="Usuário atualizado com sucesso!", text_color="green")
        except Exception as e:
            resultado_cadastro.configure(text=f"Erro: {e}", text_color="red")
    else:
        resultado_cadastro.configure(text="Preencha todos os campos!", text_color="red")

# Função excluir cadastro
def validar_exclusao():
    cpf = campo_cpf.get()

    if cpf:
        try:
            ok = excluir_usuario(cpf)  # chama a função do Cadastro.py
            if ok:
                resultado_cadastro.configure(text="Usuário excluído com sucesso!", text_color="green")
            else:
                resultado_cadastro.configure(text="Erro ao excluir usuário.", text_color="red")
        except Exception as e:
            resultado_cadastro.configure(text=f"Erro: {e}", text_color="red")
    else:
        resultado_cadastro.configure(text="Informe o CPF para excluir.", text_color="red")
# Botões
ctk.CTkButton(app, text="Cadastrar", command=validar_cadastro).pack(pady=20)
ctk.CTkButton(app, text="Mostrar cadastros", command=mostrar_usuarios).pack(pady=20)
ctk.CTkButton(app, text="Atualizar cadastro", command=update_usuario).pack(pady=20)
ctk.CTkButton(app, text="Excluir usuário", command=validar_exclusao).pack(pady=20)

app.mainloop()