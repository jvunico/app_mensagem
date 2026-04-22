import flet as ft
import requests
import frases

# Configurações de conexão
URL_BASE = "https://cutuksptmchfsmhqvxgw.supabase.co/rest/v1/usuarios"
CHAVE_API = "sb_publishable_nZRvWdVbctpTdQtD2sisIw_L7ltY5T0"
HEADERS = {
    "apikey": CHAVE_API,
    "Authorization": f"Bearer {CHAVE_API}",
    "Content-Type": "application/json",
    "Prefer": "return=representation" # Importante para retornar o objeto após POST
}

def exibir_dashboard(page: ft.Page, aluno, voltar_login_funcao):
    try:
        page.clean()
        page.bgcolor = "white"
        
        id_usuario = aluno.get('id')

        txt_frase = ft.TextField(
            label="O que você está pensando?",
            hint_text="Digite sua frase aqui...", 
            value=aluno.get('frase', ""),
            width=380,
            border_radius=10,
            color="black",
            multiline=True
        )
        
        lbl_status = ft.Text("", weight="bold")

        def salvar_frase_banco(e):
            btn_salvar.disabled = True
            btn_salvar.content = ft.ProgressRing(width=20, height=20)
            page.update()

            try:
                url_patch = f"{URL_BASE}?id=eq.{id_usuario}"
                res = requests.patch(url_patch, json={"frase": txt_frase.value}, headers=HEADERS)
                
                if res.status_code in [200, 204]:
                    lbl_status.value, lbl_status.color = "✅ Frase salva com sucesso!", "green"
                    aluno['frase'] = txt_frase.value 
                else:
                    lbl_status.value, lbl_status.color = f"❌ Erro: {res.status_code}", "red"
            except Exception as ex:
                lbl_status.value, lbl_status.color = "⚠️ Erro de conexão", "orange"
                print(ex)

            btn_salvar.disabled = False
            btn_salvar.content = ft.Text("Salvar no Mural")
            page.update()

        btn_salvar = ft.FilledButton("Salvar no Mural", width=300, height=50, on_click=salvar_frase_banco)
        btn_ver_todos = ft.OutlinedButton(
            "Ver Mural da Turma", 
            width=300, 
            height=50,
            on_click=lambda _: frases.exibir_lista_frases(page, aluno, lambda _: exibir_dashboard(page, aluno, voltar_login_funcao))
        )

        page.add(
            ft.Column([
                ft.Icon(ft.Icons.CHAT_ROUNDED, size=70, color="blue"),
                ft.Text(f"Olá, {aluno['nome']}!", size=28, weight="bold", color="black"),
                ft.Divider(height=20, color="transparent"),
                txt_frase,
                lbl_status,
                btn_salvar,
                ft.Divider(height=10, color="transparent"),
                btn_ver_todos,
                ft.Divider(height=20, color="transparent"),
                ft.TextButton("Sair do Sistema", on_click=voltar_login_funcao, style=ft.ButtonStyle(color="red"))
            ], horizontal_alignment="center")
        )
        page.update()
    except Exception as e:
        print(f"ERRO NO DASHBOARD: {e}")