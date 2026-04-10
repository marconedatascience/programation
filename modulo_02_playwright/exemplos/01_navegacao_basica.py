"""
Modulo 02 - Exemplo 01: Navegacao Basica com Playwright
========================================================
Aprenda a navegar em sites, clicar em links e interagir
com paginas web.

Execute: python modulo_02_playwright/exemplos/01_navegacao_basica.py
"""

from playwright.sync_api import sync_playwright


def navegacao_simples():
    """Demonstra navegacao basica em um site."""
    print("=== Navegacao Simples ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # 1. Navegar para uma URL
        print("1. Navegando para python.org...")
        page.goto("https://www.python.org")
        print(f"   Titulo: {page.title()}")
        print(f"   URL: {page.url}")

        # 2. Navegar para outra pagina
        print("\n2. Navegando para a pagina de documentacao...")
        page.goto("https://docs.python.org/3/")
        print(f"   Titulo: {page.title()}")

        # 3. Voltar para a pagina anterior
        print("\n3. Voltando para a pagina anterior...")
        page.go_back()
        print(f"   Titulo: {page.title()}")

        # 4. Avancar para a proxima pagina
        print("\n4. Avancando para a proxima pagina...")
        page.go_forward()
        print(f"   Titulo: {page.title()}")

        # 5. Recarregar a pagina
        print("\n5. Recarregando a pagina...")
        page.reload()
        print(f"   Titulo: {page.title()}")

        browser.close()
        print("\nNavegacao simples concluida!")


def multiplas_abas():
    """Demonstra como trabalhar com multiplas abas."""
    print("\n=== Multiplas Abas ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()

        # Abrir primeira aba
        pagina1 = context.new_page()
        pagina1.goto("https://www.python.org")
        print(f"Aba 1: {pagina1.title()}")

        # Abrir segunda aba
        pagina2 = context.new_page()
        pagina2.goto("https://docs.python.org/3/")
        print(f"Aba 2: {pagina2.title()}")

        # Abrir terceira aba
        pagina3 = context.new_page()
        pagina3.goto("https://pypi.org")
        print(f"Aba 3: {pagina3.title()}")

        # Listar todas as paginas abertas
        print(f"\nTotal de abas abertas: {len(context.pages)}")

        # Fechar todas
        browser.close()
        print("Todas as abas fechadas!")


def extrair_informacoes():
    """Demonstra como extrair informacoes de uma pagina."""
    print("\n=== Extrair Informacoes da Pagina ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto("https://www.python.org")

        # Extrair titulo
        titulo = page.title()
        print(f"Titulo: {titulo}")

        # Extrair URL atual
        url = page.url
        print(f"URL: {url}")

        # Extrair texto de um elemento
        try:
            descricao = page.inner_text(".introduction")
            print(f"Descricao: {descricao[:100]}...")
        except Exception:
            print("Elemento de descricao nao encontrado")

        # Extrair atributo de um elemento
        try:
            links = page.query_selector_all("a")
            print(f"\nTotal de links na pagina: {len(links)}")

            # Mostrar os primeiros 5 links
            print("\nPrimeiros 5 links:")
            for i, link in enumerate(links[:5], 1):
                href = link.get_attribute("href") or "N/A"
                texto = link.inner_text().strip() or "Sem texto"
                print(f"  {i}. {texto[:40]} -> {href[:60]}")
        except Exception as e:
            print(f"Erro ao extrair links: {e}")

        browser.close()
        print("\nExtracao de informacoes concluida!")


if __name__ == "__main__":
    print("=" * 60)
    print("  EXEMPLO 01 - Navegacao Basica com Playwright")
    print("=" * 60)

    navegacao_simples()
    multiplas_abas()
    extrair_informacoes()

    print("\n" + "=" * 60)
    print("  Exemplo concluido!")
    print("=" * 60)
