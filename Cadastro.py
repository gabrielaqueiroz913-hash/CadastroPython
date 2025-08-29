import mysql.connector
import customtkinter as ctk

conexao = mysql.connector.connect(
    host="localhost",
    user="Gabs",
    password="196317",
    database="BD_cadastro"
)

def inserir_usuario(nome, cpf, nac, senha):
    conexao = mysql.connector.connect(
        host="localhost",
        user="Gabs",
        password="196317",
        database="BD_cadastro"
    )

    comando = "INSERT INTO cadastro (nome, cpf, nac, senha) VALUES (%s, %s, %s, %s)"
    valores = (nome, cpf, nac, senha)
    cursor = conexao.cursor()
    cursor.execute(comando, valores)

    conexao.commit()
    cursor.close()
    conexao.close()
    print(f"Usuário inserido: {nome}, {cpf}, {senha}, {nac}")

def ler_usuario(nome, cpf, nac, senha):
    Usuarios = ctk.CTkToplevel(app)
    usuarios.title("Usuários")
    usuarios.geometry("300x200")
    
    cursor = conexao.cursor()
    comando = ('SELECT * FROM cadastro')
    dados = cursor.fetchall()
    valores = (nome, cpf, nac, senha)
    cursor.execute(comando, valores)
    conexao.close()
    cursor.close()   

def atualizar_usuario(nome, cpf, nac, senha):
    cursor = conexao.cursor()
    comando = 'UPDATE cadastro SET nome=%s, senha=%s, nac=%s WHERE cpf=%s'
    valores = (nome, senha, nac, cpf)
    cursor.execute(comando, valores)

    conexao.commit()
    cursor.close()
    conexao.close()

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

def abrir_Usuarios():
    try:
        conexao = mysql.connector.connect(
            host="localhost",
            user="Gabs",
            password="196317",
            database="BD_cadastro"
        )
        cursor = conexao.cursor()
        cursor.execute("SELECT nome, cpf, nac FROM cadastro")
        dados = cursor.fetchall()
        cursor.close()
        conexao.close()
        return dados
    except Exception as e:
        print(f"Erro ao abrir usuários: {e}")
        return []
    
def excluir_usuario(cpf):
    try:
        conexao = mysql.connector.connect(
            host="localhost",
            user="Gabs",
            password="196317",
            database="BD_cadastro"
        )
        cursor = conexao.cursor()
        comando = "DELETE FROM cadastro WHERE cpf=%s"
        cursor.execute(comando, (cpf,))

        conexao.commit()
        cursor.close()
        conexao.close()

        print(f"Usuário com CPF {cpf} excluído com sucesso.")
        return True
    except Exception as e:
        print(f"Erro ao excluir usuário: {e}")
        return False


