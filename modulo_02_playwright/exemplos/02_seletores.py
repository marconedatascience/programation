"""
Modulo 02 - Exemplo 02: Seletores no Playwright
=================================================
Aprenda a encontrar elementos na pagina usando diferentes
tipos de seletores: CSS, XPath, texto e role.

Execute: python modulo_02_playwright/exemplos/02_seletores.py
"""

from playwright.sync_api import sync_playwright


def seletores_css():
    """Demonstra o uso de seletores CSS."""
    print("=== Seletores CSS ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Usar uma pagina HTML de exemplo
        page.set_content("""
        <html>
        <body>
            <h1 id="titulo">Pagina de Exemplo</h1>
            <div class="conteudo">
                <p class="destaque">Primeiro paragrafo</p>
                <p>Segundo paragrafo</p>
                <ul>
                    <li>Item 1</li>
                    <li>Item 2</li>
                    <li>Item 3</li>
                </ul>
            </div>
            <form id="formulario">
                <input type="text" name="nome" placeholder="Seu nome">
                <input type="email" name="email" placeholder="Seu e-mail">
                <button type="submit" class="btn btn-primary">Enviar</button>
            </form>
            <div data-testid="resultado">Area de resultado</div>
        </body>
        </html>
        """)

        # Seletor por ID
        titulo = page.inner_text("#titulo")
        print(f"Por ID (#titulo): {titulo}")

        # Seletor por classe
        destaque = page.inner_text(".destaque")
        print(f"Por classe (.destaque): {destaque}")

        # Seletor por tag
        paragrafos = page.query_selector_all("p")
        print(f"Por tag (p): {len(paragrafos)} paragrafos encontrados")

        # Seletor por atributo
        campo_nome = page.query_selector('input[name="nome"]')
        placeholder = campo_nome.get_attribute("placeholder")
        print(f"Por atributo (input[name='nome']): placeholder = {placeholder}")

        # Seletor composto
        itens = page.query_selector_all(".conteudo ul li")
        print(f"Composto (.conteudo ul li): {len(itens)} itens")
        for item in itens:
            print(f"  - {item.inner_text()}")

        # Seletor por data-testid
        resultado = page.inner_text('[data-testid="resultado"]')
        print(f"Por data-testid: {resultado}")

        browser.close()


def seletores_texto():
    """Demonstra o uso de seletores por texto."""
    print("\n=== Seletores por Texto ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.set_content("""
        <html>
        <body>
            <button>Salvar</button>
            <button>Cancelar</button>
            <a href="/perfil">Meu Perfil</a>
            <a href="/config">Configuracoes</a>
            <p>Bem-vindo ao sistema!</p>
        </body>
        </html>
        """)

        # Seletor por texto exato
        botao = page.query_selector("text=Salvar")
        print(f"Texto exato 'Salvar': tag = {botao.evaluate('el => el.tagName')}")

        # Seletor por texto parcial (usando regex)
        link = page.query_selector("text=/Perfil/")
        href = link.get_attribute("href")
        print(f"Texto parcial '/Perfil/': href = {href}")

        # Verificar se texto existe na pagina
        contem_boas_vindas = page.is_visible("text=Bem-vindo")
        print(f"Pagina contem 'Bem-vindo': {contem_boas_vindas}")

        browser.close()


def seletores_xpath():
    """Demonstra o uso de seletores XPath."""
    print("\n=== Seletores XPath ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.set_content("""
        <html>
        <body>
            <table id="dados">
                <tr><th>Nome</th><th>Idade</th><th>Cidade</th></tr>
                <tr><td>Ana</td><td>25</td><td>Sao Paulo</td></tr>
                <tr><td>Bruno</td><td>30</td><td>Rio de Janeiro</td></tr>
                <tr><td>Carla</td><td>28</td><td>Belo Horizonte</td></tr>
            </table>
        </body>
        </html>
        """)

        # XPath para encontrar todas as linhas da tabela
        linhas = page.query_selector_all("xpath=//table[@id='dados']/tr")
        print(f"Linhas na tabela: {len(linhas)}")

        # XPath para encontrar celulas especificas
        nomes = page.query_selector_all("xpath=//table[@id='dados']/tr/td[1]")
        print("Nomes encontrados:")
        for nome in nomes:
            print(f"  - {nome.inner_text()}")

        # XPath com condicao
        cidade_sp = page.query_selector(
            "xpath=//td[text()='Sao Paulo']"
        )
        if cidade_sp:
            print(f"Encontrada cidade: {cidade_sp.inner_text()}")

        browser.close()


def seletores_role():
    """Demonstra o uso de seletores por role (acessibilidade)."""
    print("\n=== Seletores por Role ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.set_content("""
        <html>
        <body>
            <nav>
                <a href="/">Home</a>
                <a href="/sobre">Sobre</a>
                <a href="/contato">Contato</a>
            </nav>
            <main>
                <h1>Titulo Principal</h1>
                <button>Clique aqui</button>
                <input type="text" aria-label="Campo de busca">
                <input type="checkbox" aria-label="Aceitar termos">
            </main>
        </body>
        </html>
        """)

        # Seletor por role - heading
        heading = page.get_by_role("heading", name="Titulo Principal")
        print(f"Heading: {heading.inner_text()}")

        # Seletor por role - button
        botao = page.get_by_role("button", name="Clique aqui")
        print(f"Button: {botao.inner_text()}")

        # Seletor por role - link
        links = page.get_by_role("link").all()
        print(f"Links encontrados: {len(links)}")
        for link in links:
            print(f"  - {link.inner_text()}")

        # Seletor por role - textbox
        campo_busca = page.get_by_role("textbox", name="Campo de busca")
        print(f"Textbox encontrado: {campo_busca.is_visible()}")

        # Seletor por role - checkbox
        checkbox = page.get_by_role("checkbox", name="Aceitar termos")
        print(f"Checkbox encontrado: {checkbox.is_visible()}")

        browser.close()


if __name__ == "__main__":
    print("=" * 60)
    print("  EXEMPLO 02 - Seletores no Playwright")
    print("=" * 60)

    seletores_css()
    seletores_texto()
    seletores_xpath()
    seletores_role()

    print("\n" + "=" * 60)
    print("  Exemplo concluido!")
    print("=" * 60)
