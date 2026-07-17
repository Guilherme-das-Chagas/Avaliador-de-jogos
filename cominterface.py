import psycopg2
import customtkinter as ctk
from tkinter import messagebox

# Define o tema escuro para a interface
ctk.set_appearance_mode("dark")


# ---------------------------
# Configuração do banco de dados
# ---------------------------
def conectar_banco():

    return psycopg2.connect(
        host="localhost",
        user="root",
        password="root",
        database="meu_jogos"
    )



def cadastrar_jogo(nome, avaliacao, status):

    conn = conectar_banco()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO jogos (nome, avaliacao, status)
        VALUES (%s, %s, %s)
        """,
        (nome, avaliacao, status)
    )

    conn.commit()

    cursor.close()
    conn.close()


# ---------------------------
# Configuração da janela principal
# ---------------------------
app = ctk.CTk()
app.title("Avaliação de Jogos")
app.geometry("1200x750")
app.configure(fg_color="#07081f")


# ---------------------------
# Cabeçalho / topo da aplicação
# ---------------------------
topo = ctk.CTkFrame(
    app,
    fg_color="#0b0b2e",
    height=90
)
topo.pack(fill="x")

titulo = ctk.CTkLabel(
    topo,
    text="🎮 AVALIAÇÃO DE JOGOS",
    font=("Arial", 40, "bold"),
    text_color="white"
)
titulo.pack(pady=20)


# ---------------------------
# Área principal de conteúdo
# ---------------------------
area = ctk.CTkFrame(app, fg_color="transparent")
area.pack(fill="both", expand=True, padx=40, pady=30)


# ---------------------------
# Formulário de cadastro do jogo
# ---------------------------
frame_form = ctk.CTkFrame(
    area,
    fg_color="#11122f",
    border_color="#00c8ff",
    border_width=2,
    corner_radius=20
)
frame_form.pack(side="left", fill="both", expand=True, padx=15)

label_form = ctk.CTkLabel(
    frame_form,
    text="🎮 Novo Jogo",
    font=("Arial", 28, "bold"),
    text_color="white"
)
label_form.pack(pady=25)

entrada_nome = ctk.CTkEntry(
    frame_form,
    placeholder_text="Nome do jogo",
    width=430,
    height=50
)
entrada_nome.pack(pady=10)

entrada_nota = ctk.CTkEntry(
    frame_form,
    placeholder_text="Nota de 0 a 10",
    width=430,
    height=50
)
entrada_nota.pack(pady=10)

entrada_status = ctk.CTkComboBox(
    frame_form,
    values=[
        "Completo",
        "Em andamento",
        "Planejado"
    ],
    width=430,
    height=50
)
entrada_status.pack(pady=10)

entrada_status.set("Status do jogo")


# ---------------------------
# Lista de jogos cadastrados
# ---------------------------
frame_lista = ctk.CTkFrame(
    area,
    fg_color="#11122f",
    border_color="#ff00cc",
    border_width=2,
    corner_radius=20
)
frame_lista.pack(side="right", fill="both", expand=True, padx=15)

label_lista = ctk.CTkLabel(
    frame_lista,
    text="🏆 Jogos Avaliados",
    font=("Arial", 28, "bold"),
    text_color="white"
)
label_lista.pack(pady=25)

scroll = ctk.CTkScrollableFrame(
    frame_lista,
    width=500,
    height=500
)
scroll.pack(fill="both", expand=True, padx=20, pady=10)


# ---------------------------
# Criação de cards para cada jogo
# ---------------------------
def criar_card(nome, nota, status):

    card = ctk.CTkFrame(
        scroll,
        fg_color="#1a1b45",
        corner_radius=15,
        border_width=1,
        border_color="#6b35ff"
    )
    card.pack(fill="x", padx=10, pady=10)

    titulo = ctk.CTkLabel(
        card,
        text=f"🎮 {nome}",
        font=("Arial", 22, "bold"),
        text_color="white"
    )
    titulo.pack(anchor="w", padx=20, pady=10)

    nota_label = ctk.CTkLabel(
        card,
        text=f"⭐ Nota: {nota}/10",
        font=("Arial", 18, "bold"),
        text_color="#ffd700"
    )
    nota_label.pack(anchor="w", padx=20)

    status_label = ctk.CTkLabel(
        card,
        text=f"📌 Status: {status}",
        font=("Arial", 16),
        text_color="#00ffcc"
    )
    status_label.pack(anchor="w", padx=20, pady=10)


# ---------------------------
# Carrega os jogos do banco no início
# ---------------------------
def carregar_jogos():

    conn = conectar_banco()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT nome, avaliacao, status
        FROM jogos
        ORDER BY id DESC
    """)

    jogos = cursor.fetchall()

    for jogo in jogos:

        nome = jogo[0]
        nota = jogo[1]
        status = jogo[2]

        criar_card(nome, nota, status)

    cursor.close()
    conn.close()


# ---------------------------
# Função do botão de cadastrar
# ---------------------------
def cadastrar():

    nome = entrada_nome.get()
    nota = entrada_nota.get()
    status = entrada_status.get()

    if nome == "" or nota == "":

        messagebox.showwarning(
            "Atenção",
            "Preencha todos os campos."
        )
        return

    try:

        nota_float = float(nota)

        if nota_float < 0 or nota_float > 10:

            messagebox.showerror(
                "Erro",
                "A nota deve ser entre 0 e 10."
            )
            return

    except:

        messagebox.showerror(
            "Erro",
            "Digite uma nota válida."
        )
        return

    # salva no banco
    cadastrar_jogo(
        nome,
        nota,
        status
    )

    # cria card na interface
    criar_card(
        nome,
        nota,
        status
    )

    # limpa os campos
    entrada_nome.delete(0, "end")
    entrada_nota.delete(0, "end")

    entrada_status.set("Status do jogo")

    messagebox.showinfo(
        "Sucesso",
        "Jogo cadastrado!"
    )


# ---------------------------
# Botão de envio do formulário
# ---------------------------
botao = ctk.CTkButton(
    frame_form,
    text="🎮 Cadastrar Jogo",
    command=cadastrar,
    width=430,
    height=60,
    fg_color="#ff007f",
    hover_color="#ff6600",
    font=("Arial", 22, "bold")
)
botao.pack(pady=30)


# ---------------------------
# Inicialização da aplicação
# ---------------------------
carregar_jogos()

app.mainloop()