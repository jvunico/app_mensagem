import flet as ft
import requests
import dashboard
import os

# Configurações de conexão
URL_BASE = "https://cutuksptmchfsmhqvxgw.supabase.co/rest/v1/usuarios"
CHAVE_API = "sb_publishable_nZRvWdVbctpTdQtD2sisIw_L7ltY5T0"
HEADERS = {
    "apikey": CHAVE_API,
    "Authorization": f"Bearer {CHAVE_API}",
    "Content-Type": "application/json",
    "Prefer": "return=representation" # Importante para retornar o objeto após POST
}

def main(page: ft.Page):
    page.title = "App - Mensageiro"
    page.theme_mode = "light"
    page.window_width, page.window_height = 450, 700
    page.vertical_alignment = "center"
    page.horizontal_alignment = "center"

    def exibir_login(e=None):
        page.clean()
        txt_email = ft.TextField(label="E-mail", width=350, border_radius=10)
        txt_senha = ft.TextField(label="Senha", width=350, password=True, can_reveal_password=True, border_radius=10)
        lbl_status = ft.Text("", weight="bold")

        def logar(e):
            if not txt_email.value or not txt_senha.value:
                lbl_status.value, lbl_status.color = "Preencha todos os campos", "red"
                page.update()
                return

            lbl_status.value = "Autenticando..."
            btn_entrar.disabled = True
            page.update()

            try:
                # Filtro Supabase: ?coluna=eq.valor&outra=eq.valor
                params = {"email": f"eq.{txt_email.value}", "senha": f"eq.{txt_senha.value}"}
                res = requests.get(URL_BASE, headers=HEADERS, params=params)
                dados = res.json()
                
                if res.status_code == 200 and len(dados) > 0:
                    dashboard.exibir_dashboard(page, dados[0], exibir_login)
                else:
                    lbl_status.value, lbl_status.color = "❌ Login incorreto!", "red"
            except Exception as err:
                lbl_status.value, lbl_status.color = f"⚠️ Erro: {err}", "orange"
            
            btn_entrar.disabled = False
            page.update()

        btn_entrar = ft.FilledButton("Entrar no Sistema", width=300, on_click=logar)
        page.add(
            ft.Icon(ft.Icons.LOCK_PERSON, size=80, color="blue"),
            ft.Text("Login MMPass", size=30, weight="bold"),
            txt_email, txt_senha, lbl_status, btn_entrar,
            ft.TextButton("Criar nova conta", on_click=exibir_cadastro)
        )
        page.update()

    def exibir_cadastro(e=None):
        page.clean()
        txt_nome = ft.TextField(label="Nome Completo", width=350, border_radius=10)
        txt_email = ft.TextField(label="E-mail", width=350, border_radius=10)
        txt_senha = ft.TextField(label="Senha", width=350, password=True, border_radius=10)
        lbl_status = ft.Text("", weight="bold")

        def cadastrar(e):
            if not txt_nome.value or not txt_email.value or not txt_senha.value: return
            corpo = {"nome": txt_nome.value, "email": txt_email.value, "senha": txt_senha.value, "frase": ""}
            try:
                res = requests.post(URL_BASE, json=corpo, headers=HEADERS)
                if res.status_code in [201, 200]:
                    exibir_login()
                else:
                    lbl_status.value = "Erro ao cadastrar"
                    page.update()
            except: 
                lbl_status.value = "Erro de conexão"
                page.update()

        page.add(
            ft.Icon(ft.Icons.ACCOUNT_CIRCLE, size=80, color="blue"),
            ft.Text("Cadastro", size=30, weight="bold"),
            txt_nome, txt_email, txt_senha, lbl_status,
            ft.FilledButton("Cadastrar", width=300, on_click=cadastrar),
            ft.TextButton("Voltar ao Login", on_click=exibir_login)
        )
        page.update()

    exibir_login()

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8080))
    ft.app(target=main, port=port, view=ft.AppView.WEB_BROWSER)