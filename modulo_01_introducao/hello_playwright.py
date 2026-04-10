"""
Modulo 01 - Hello Playwright!
=============================
Seu primeiro script de automacao web com Playwright.
Este exemplo abre o Google, faz uma busca e captura uma screenshot.

Execute: python modulo_01_introducao/hello_playwright.py
"""

from playwright.sync_api import sync_playwright


def hello_playwright():
    """Primeiro exemplo com Playwright - busca no Google."""
    print("Iniciando Playwright...")

    with sync_playwright() as p:
        # Abre o navegador (headless=False para ver o navegador)
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Navega para o Google
        print("Abrindo Google...")
        page.goto("https://www.google.com")

        # Captura o titulo da pagina
        titulo = page.title()
        print(f"Titulo da pagina: {titulo}")

        # Faz uma busca
        print("Fazendo busca por 'Python automacao'...")
        page.fill('textarea[name="q"]', "Python automacao")
        page.keyboard.press("Enter")

        # Espera os resultados carregarem
        page.wait_for_load_state("networkidle")

        # Captura screenshot dos resultados
        page.screenshot(path="screenshot_busca.png")
        print("Screenshot salva como 'screenshot_busca.png'")

        # Pega o titulo da pagina de resultados
        titulo_resultados = page.title()
        print(f"Titulo dos resultados: {titulo_resultados}")

        # Conta quantos resultados apareceram
        resultados = page.query_selector_all("h3")
        print(f"Encontrados {len(resultados)} resultados na pagina")

        # Mostra os primeiros 5 resultados
        print("\nPrimeiros resultados:")
        for i, resultado in enumerate(resultados[:5], 1):
            texto = resultado.inner_text()
            print(f"  {i}. {texto}")

        # Fecha o navegador
        browser.close()
        print("\nNavegador fechado. Primeiro exemplo concluido!")


if __name__ == "__main__":
    hello_playwright()
