"""
Modulo 02 - Exemplo 06: Login Automatico com Playwright
========================================================
Aprenda a fazer login automatico em sites, gerenciar cookies
e manter sessoes persistentes.

Execute: python modulo_02_playwright/exemplos/06_login_automatico.py
"""

import json

from playwright.sync_api import sync_playwright


def login_basico():
    """Demonstra login automatico em um formulario."""
    print("=== Login Basico ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Simular pagina de login
        page.set_content("""
        <html>
        <head>
            <style>
                body { font-family: Arial; display: flex; justify-content: center;
                       align-items: center; height: 100vh; margin: 0;
                       background: #f0f2f5; }
                .login-box { background: white; padding: 40px; border-radius: 8px;
                             box-shadow: 0 2px 10px rgba(0,0,0,0.1); width: 300px; }
                input { width: 100%; padding: 10px; margin: 10px 0;
                        box-sizing: border-box;
                        border: 1px solid #ddd; border-radius: 4px; }
                button { width: 100%; padding: 10px; background: #1877f2; color: white;
                         border: none; border-radius: 4px; cursor: pointer;
                         font-size: 16px; }
                .mensagem { color: green; text-align: center; margin-top: 10px; }
                .erro { color: red; text-align: center; margin-top: 10px; }
            </style>
        </head>
        <body>
            <div class="login-box">
                <h2>Login</h2>
                <form id="loginForm">
                    <input type="email" id="email" placeholder="E-mail" required>
                    <input type="password" id="senha" placeholder="Senha" required>
                    <button type="submit">Entrar</button>
                </form>
                <div id="resultado"></div>
            </div>
            <script>
                document.getElementById('loginForm').addEventListener('submit', (e) => {
                    e.preventDefault();
                    const email = document.getElementById('email').value;
                    const senha = document.getElementById('senha').value;
                    const resultado = document.getElementById('resultado');
                    if (email === 'usuario@teste.com' && senha === 'senha123') {
                        resultado.className = 'mensagem';
                        resultado.textContent = 'Login realizado com sucesso!';
                        document.cookie = 'session=abc123; path=/';
                    } else {
                        resultado.className = 'erro';
                        resultado.textContent = 'E-mail ou senha incorretos';
                    }
                });
            </script>
        </body>
        </html>
        """)

        # Fazer login
        print("Preenchendo credenciais...")
        page.fill("#email", "usuario@teste.com")
        page.fill("#senha", "senha123")

        print("Clicando em Entrar...")
        page.click('button[type="submit"]')

        # Verificar resultado
        page.wait_for_selector("#resultado")
        resultado = page.inner_text("#resultado")
        print(f"Resultado: {resultado}")

        # Verificar cookies
        cookies = page.context.cookies()
        print(f"\nCookies apos login: {len(cookies)}")
        for cookie in cookies:
            print(f"  {cookie['name']} = {cookie['value']}")

        browser.close()


def login_com_espera():
    """Demonstra login com espera por redirecionamento."""
    print("\n=== Login com Redirecionamento ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Simular sistema com login e redirecionamento
        page.set_content("""
        <html>
        <body>
            <div id="pagina-login">
                <h1>Pagina de Login</h1>
                <input type="email" id="email" placeholder="E-mail">
                <input type="password" id="senha" placeholder="Senha">
                <button id="btnLogin">Entrar</button>
            </div>
            <div id="pagina-dashboard" style="display:none">
                <h1>Dashboard</h1>
                <p>Bem-vindo, <span id="nomeUsuario"></span>!</p>
                <ul>
                    <li>Vendas: R$ 50.000</li>
                    <li>Pedidos: 150</li>
                    <li>Clientes: 85</li>
                </ul>
            </div>
            <script>
                document.getElementById('btnLogin').addEventListener('click', () => {
                    const email = document.getElementById('email').value;
                    // Simular delay de autenticacao
                    setTimeout(() => {
                        document.getElementById('pagina-login').style.display = 'none';
                        var dash = document.getElementById('pagina-dashboard');
                        dash.style.display = 'block';
                        document.getElementById('nomeUsuario').textContent = email;
                    }, 1000);
                });
            </script>
        </body>
        </html>
        """)

        # Login
        print("Fazendo login...")
        page.fill("#email", "admin@empresa.com")
        page.fill("#senha", "admin123")
        page.click("#btnLogin")

        # Esperar dashboard aparecer
        print("Esperando redirecionamento...")
        page.wait_for_selector("#pagina-dashboard", state="visible")

        # Extrair dados do dashboard
        nome = page.inner_text("#nomeUsuario")
        print(f"Logado como: {nome}")

        itens = page.query_selector_all("#pagina-dashboard li")
        print("\nDados do Dashboard:")
        for item in itens:
            print(f"  {item.inner_text()}")

        browser.close()


def salvar_e_restaurar_sessao():
    """Demonstra como salvar e restaurar sessao (cookies)."""
    print("\n=== Salvar e Restaurar Sessao ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)

        # Primeira sessao - fazer login e salvar cookies
        print("--- Primeira Sessao ---")
        context1 = browser.new_context()
        page1 = context1.new_page()

        page1.set_content("""
        <html><body>
            <h1>Sistema</h1>
            <script>document.cookie = 'session=token_abc123; path=/';</script>
            <script>document.cookie = 'user=admin; path=/';</script>
            <p>Logado com sucesso</p>
        </body></html>
        """)

        # Salvar cookies
        cookies = context1.cookies()
        with open("cookies_sessao.json", "w") as f:
            json.dump(cookies, f, indent=2)
        print(f"Cookies salvos: {len(cookies)} cookies")
        for c in cookies:
            print(f"  {c['name']} = {c['value']}")

        # Salvar estado completo da sessao
        storage = context1.storage_state()
        with open("sessao_completa.json", "w") as f:
            json.dump(storage, f, indent=2)
        print("Estado da sessao salvo em 'sessao_completa.json'")

        context1.close()

        # Segunda sessao - restaurar cookies
        print("\n--- Segunda Sessao (restaurada) ---")
        context2 = browser.new_context(
            storage_state="sessao_completa.json"
        )
        page2 = context2.new_page()
        page2.goto("about:blank")

        # Verificar cookies restaurados
        cookies_restaurados = context2.cookies()
        print(f"Cookies restaurados: {len(cookies_restaurados)} cookies")
        for c in cookies_restaurados:
            print(f"  {c['name']} = {c['value']}")

        context2.close()
        browser.close()


def login_com_env():
    """Demonstra como usar variaveis de ambiente para credenciais."""
    print("\n=== Login com Variaveis de Ambiente ===\n")

    import os

    # Simular variaveis de ambiente (em producao, use .env ou variavel real)
    os.environ.setdefault("LOGIN_EMAIL", "usuario@exemplo.com")
    os.environ.setdefault("LOGIN_SENHA", "senha_segura")

    email = os.environ.get("LOGIN_EMAIL")
    senha = os.environ.get("LOGIN_SENHA")

    print(f"E-mail (do ambiente): {email}")
    print(f"Senha (do ambiente): {'*' * len(senha)}")

    print("\nDica: Use o pacote python-dotenv para carregar de arquivos .env:")
    print("  from dotenv import load_dotenv")
    print("  load_dotenv()")
    print("  email = os.getenv('LOGIN_EMAIL')")

    print("\nNUNCA coloque credenciais diretamente no codigo!")
    print("Sempre use variaveis de ambiente ou arquivos .env")


if __name__ == "__main__":
    print("=" * 60)
    print("  EXEMPLO 06 - Login Automatico com Playwright")
    print("=" * 60)

    login_basico()
    login_com_espera()
    salvar_e_restaurar_sessao()
    login_com_env()

    print("\n" + "=" * 60)
    print("  Exemplo concluido!")
    print("=" * 60)
