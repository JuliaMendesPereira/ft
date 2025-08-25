import flet as ft

lista=[]

def main(page: ft.Page):
    page.theme_mode="dark"

    def clique(e):
        print("usuario encontrado")

       
    texto = ft.Text("nome", size=30,color="blue")
    entrada_de_dados = ft.TextField(focused_border_color="grey")
    entrada_de_dados_senha = ft.TextField(password=True,can_reveal_password=True,border_color="grey")
    botao = ft.ElevatedButton("clique aqui !",on_click=clique)
    page.add(ft.Row({texto,entrada_de_dados}),
        ft.Row([entrada_de_dados_senha,botao]))
    
ft.app(target=main)