import flet as ft
import requests
import urllib.parse

# Configurações de conexão
URL_BASE = "https://cutuksptmchfsmhqvxgw.supabase.co/rest/v1/usuarios"
CHAVE_API = "sb_publishable_nZRvWdVbctpTdQtD2sisIw_L7ltY5T0"
HEADERS = {
    "apikey": CHAVE_API,
    "Authorization": f"Bearer {CHAVE_API}",
    "Content-Type": "application/json",
    "Prefer": "return=representation" # Importante para retornar o objeto após POST
}
def exibir_qr_final(page: ft.Page, nome, frase, voltar_funcao):
    page.clean()
    frase_url = urllib.parse.quote(str(frase))
    url_qr = f"https://api.qrserver.com/v1/create-qr-code/?size=300x300&data={frase_url}"
    
    page.add(
        ft.Column([
            ft.Row([
                ft.IconButton(icon=ft.Icons.ARROW_BACK, on_click=voltar_funcao, icon_color="blue"),
                ft.Text(f"QR de {nome}", size=22, weight="bold", color="black")
            ]),
            ft.Container(content=ft.Image(src=url_qr, width=300, height=300), padding=20),
            ft.Text("Aponte a câmera para ler", color="grey")
        ], horizontal_alignment="center")
    )
    page.update()

def exibir_lista_frases(page: ft.Page, aluno_logado, voltar_dashboard):
    page.clean()
    lista = ft.ListView(expand=True, spacing=10, padding=20)

    try:
        # GET para trazer todos, ordenando por nome
        res = requests.get(f"{URL_BASE}?select=*&order=nome.asc", headers=HEADERS)
        usuarios = res.json()
        usuario_ordenados = sorted(usuarios, key=lambda x: x['nome']. lower())
        
        for u in usuarios:
            nome_u = u.get('nome')
            frase_u = u.get('frase')
            
            if frase_u: # Só mostra quem tem frase
                lista.controls.append(
                    ft.Container(
                        content=ft.ListTile(
                            leading=ft.Icon(ft.Icons.PERSON_PIN, color="blue"),
                            title=ft.Text(nome_u, color="black", weight="bold"),
                            subtitle=ft.Text(frase_u, max_lines=1),
                            trailing=ft.Icon(ft.Icons.QR_CODE, color="blue"),
                        ),
                        border=ft.border.all(1, "grey300"),
                        border_radius=10,
                        on_click=lambda e, n=nome_u, f=frase_u: exibir_qr_final(
                            page, n, f, lambda _: exibir_lista_frases(page, aluno_logado, voltar_dashboard)
                        )
                    )
                )
    except Exception as err:
        print(f"Erro ao carregar: {err}")

    page.add(
        ft.Row([
            ft.IconButton(icon=ft.Icons.ARROW_BACK, on_click=voltar_dashboard),
            ft.Text("Mural da Turma", size=25, weight="bold")
        ]),
        lista
    )
    page.update()