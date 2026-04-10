"""
Modulo 02 - Exemplo 05: Screenshots e PDF com Playwright
=========================================================
Aprenda a capturar screenshots de paginas web e gerar PDFs
automaticamente.

Execute: python modulo_02_playwright/exemplos/05_screenshots.py
"""

from playwright.sync_api import sync_playwright


def screenshot_pagina_completa():
    """Captura screenshot de uma pagina web completa."""
    print("=== Screenshot de Pagina Completa ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.set_content("""
        <html>
        <head>
            <style>
                body { font-family: Arial; margin: 20px; }
                .card { border: 1px solid #ddd; padding: 15px; margin: 10px 0;
                         border-radius: 8px; }
                .card h3 { color: #333; }
                .card p { color: #666; }
            </style>
        </head>
        <body>
            <h1>Dashboard de Vendas</h1>
            <div class="card">
                <h3>Vendas Totais</h3>
                <p>R$ 150.000,00</p>
            </div>
            <div class="card">
                <h3>Pedidos do Mes</h3>
                <p>342 pedidos</p>
            </div>
            <div class="card">
                <h3>Ticket Medio</h3>
                <p>R$ 438,60</p>
            </div>
        </body>
        </html>
        """)

        # Screenshot da pagina inteira
        page.screenshot(path="screenshot_dashboard.png")
        print("Screenshot salva: screenshot_dashboard.png")

        # Screenshot em tela cheia (full page)
        page.screenshot(path="screenshot_fullpage.png", full_page=True)
        print("Screenshot full page: screenshot_fullpage.png")

        browser.close()


def screenshot_elemento():
    """Captura screenshot de um elemento especifico."""
    print("\n=== Screenshot de Elemento Especifico ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.set_content("""
        <html>
        <head>
            <style>
                .grafico {
                    width: 400px; height: 200px;
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    border-radius: 10px; padding: 20px; color: white;
                    display: flex; align-items: center; justify-content: center;
                    font-size: 24px; font-family: Arial;
                }
                .tabela { border-collapse: collapse; margin: 20px 0; }
                .tabela td, .tabela th {
                    border: 1px solid #ddd; padding: 8px; text-align: left;
                }
                .tabela th { background-color: #4CAF50; color: white; }
            </style>
        </head>
        <body>
            <h1>Relatorio Mensal</h1>
            <div class="grafico" id="grafico">
                Grafico de Vendas - 2024
            </div>
            <table class="tabela" id="tabela">
                <tr><th>Mes</th><th>Vendas</th><th>Meta</th></tr>
                <tr><td>Janeiro</td><td>R$ 50.000</td><td>R$ 45.000</td></tr>
                <tr><td>Fevereiro</td><td>R$ 48.000</td><td>R$ 45.000</td></tr>
                <tr><td>Marco</td><td>R$ 55.000</td><td>R$ 50.000</td></tr>
            </table>
        </body>
        </html>
        """)

        # Screenshot de apenas o grafico
        grafico = page.query_selector("#grafico")
        grafico.screenshot(path="screenshot_grafico.png")
        print("Screenshot do grafico: screenshot_grafico.png")

        # Screenshot de apenas a tabela
        tabela = page.query_selector("#tabela")
        tabela.screenshot(path="screenshot_tabela.png")
        print("Screenshot da tabela: screenshot_tabela.png")

        browser.close()


def screenshot_com_viewport():
    """Captura screenshots com diferentes tamanhos de viewport."""
    print("\n=== Screenshots com Diferentes Viewports ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)

        # Pagina responsiva de exemplo
        html_responsivo = """
        <html>
        <head>
            <meta name="viewport" content="width=device-width, initial-scale=1">
            <style>
                body { font-family: Arial; margin: 0; padding: 20px; }
                .container { max-width: 1200px; margin: 0 auto; }
                h1 { text-align: center; }
                .grid {
                    display: grid;
                    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                    gap: 15px;
                }
                .card {
                    border: 1px solid #ddd; padding: 15px;
                    border-radius: 8px; text-align: center;
                }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>Site Responsivo</h1>
                <div class="grid">
                    <div class="card"><h3>Card 1</h3><p>Conteudo</p></div>
                    <div class="card"><h3>Card 2</h3><p>Conteudo</p></div>
                    <div class="card"><h3>Card 3</h3><p>Conteudo</p></div>
                    <div class="card"><h3>Card 4</h3><p>Conteudo</p></div>
                </div>
            </div>
        </body>
        </html>
        """

        viewports = [
            {"width": 1920, "height": 1080, "nome": "desktop"},
            {"width": 768, "height": 1024, "nome": "tablet"},
            {"width": 375, "height": 812, "nome": "mobile"},
        ]

        for vp in viewports:
            page = browser.new_page(
                viewport={"width": vp["width"], "height": vp["height"]}
            )
            page.set_content(html_responsivo)

            nome_arquivo = f"screenshot_{vp['nome']}_{vp['width']}x{vp['height']}.png"
            page.screenshot(path=nome_arquivo)
            print(f"Screenshot {vp['nome']}: {nome_arquivo}")
            page.close()

        browser.close()


def gerar_pdf():
    """Gera PDF de uma pagina web."""
    print("\n=== Gerar PDF ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.set_content("""
        <html>
        <head>
            <style>
                body { font-family: Arial; margin: 40px; }
                h1 { color: #333; border-bottom: 2px solid #4CAF50;
                     padding-bottom: 10px; }
                table { width: 100%; border-collapse: collapse; margin: 20px 0; }
                td, th { border: 1px solid #ddd; padding: 10px; text-align: left; }
                th { background-color: #4CAF50; color: white; }
                .total { font-weight: bold; font-size: 18px; text-align: right; }
                @media print {
                    body { margin: 0; }
                }
            </style>
        </head>
        <body>
            <h1>Relatorio de Vendas - Marco 2024</h1>
            <p>Gerado automaticamente por Playwright</p>
            <table>
                <tr><th>Produto</th><th>Qtd</th><th>Valor Unit.</th><th>Total</th></tr>
                <tr><td>Notebook Dell</td><td>10</td>
                    <td>R$ 4.500</td><td>R$ 45.000</td></tr>
                <tr><td>Mouse Logitech</td><td>30</td>
                    <td>R$ 150</td><td>R$ 4.500</td></tr>
                <tr><td>Teclado Mecanico</td><td>20</td>
                    <td>R$ 350</td><td>R$ 7.000</td></tr>
                <tr><td>Monitor 27"</td><td>8</td>
                    <td>R$ 2.000</td><td>R$ 16.000</td></tr>
            </table>
            <p class="total">Total Geral: R$ 72.500,00</p>
        </body>
        </html>
        """)

        # Gerar PDF
        page.pdf(
            path="relatorio_vendas.pdf",
            format="A4",
            margin={"top": "20mm", "bottom": "20mm", "left": "15mm", "right": "15mm"},
            print_background=True,
        )
        print("PDF gerado: relatorio_vendas.pdf")

        browser.close()


if __name__ == "__main__":
    print("=" * 60)
    print("  EXEMPLO 05 - Screenshots e PDF com Playwright")
    print("=" * 60)

    screenshot_pagina_completa()
    screenshot_elemento()
    screenshot_com_viewport()
    gerar_pdf()

    print("\n" + "=" * 60)
    print("  Exemplo concluido!")
    print("=" * 60)
