"""
Modulo 02 - Exemplo 04: Web Scraping com Playwright
====================================================
Aprenda a extrair dados de paginas web de forma automatica.
Exemplos praticos de scraping de noticias, tabelas e listas.

Execute: python modulo_02_playwright/exemplos/04_web_scraping.py
"""

import json

from playwright.sync_api import sync_playwright


def scraping_tabela():
    """Extrai dados de uma tabela HTML."""
    print("=== Web Scraping de Tabela ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Pagina HTML com tabela de exemplo
        page.set_content("""
        <html>
        <body>
            <h1>Vendas do Mes</h1>
            <table id="vendas">
                <thead>
                    <tr>
                        <th>Produto</th>
                        <th>Quantidade</th>
                        <th>Preco</th>
                        <th>Total</th>
                    </tr>
                </thead>
                <tbody>
                    <tr><td>Notebook</td><td>15</td>
                        <td>R$ 3.500</td><td>R$ 52.500</td></tr>
                    <tr><td>Mouse</td><td>50</td><td>R$ 89</td><td>R$ 4.450</td></tr>
                    <tr><td>Teclado</td><td>35</td><td>R$ 150</td><td>R$ 5.250</td></tr>
                    <tr><td>Monitor</td><td>20</td>
                        <td>R$ 1.200</td><td>R$ 24.000</td></tr>
                    <tr><td>Headset</td><td>40</td><td>R$ 200</td><td>R$ 8.000</td></tr>
                </tbody>
            </table>
        </body>
        </html>
        """)

        # Extrair cabecalhos
        cabecalhos = page.query_selector_all("#vendas thead th")
        nomes_colunas = [th.inner_text() for th in cabecalhos]
        print(f"Colunas: {nomes_colunas}")

        # Extrair dados das linhas
        linhas = page.query_selector_all("#vendas tbody tr")
        dados = []

        for linha in linhas:
            celulas = linha.query_selector_all("td")
            valores = [celula.inner_text() for celula in celulas]
            registro = dict(zip(nomes_colunas, valores))
            dados.append(registro)

        # Mostrar dados extraidos
        print(f"\nTotal de registros: {len(dados)}")
        print("\nDados extraidos:")
        for item in dados:
            print(f"  {item}")

        # Salvar como JSON
        with open("vendas_extraidas.json", "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=2)
        print("\nDados salvos em 'vendas_extraidas.json'")

        browser.close()


def scraping_lista():
    """Extrai dados de listas HTML."""
    print("\n=== Web Scraping de Lista ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.set_content("""
        <html>
        <body>
            <h1>Linguagens de Programacao Populares</h1>
            <div class="ranking">
                <div class="item" data-posicao="1">
                    <h3 class="nome">Python</h3>
                    <span class="porcentagem">28.11%</span>
                    <p class="descricao">Versatil, usada em IA, web e automacao</p>
                </div>
                <div class="item" data-posicao="2">
                    <h3 class="nome">JavaScript</h3>
                    <span class="porcentagem">17.23%</span>
                    <p class="descricao">Essencial para desenvolvimento web</p>
                </div>
                <div class="item" data-posicao="3">
                    <h3 class="nome">Java</h3>
                    <span class="porcentagem">13.48%</span>
                    <p class="descricao">Popular em aplicacoes empresariais</p>
                </div>
                <div class="item" data-posicao="4">
                    <h3 class="nome">C++</h3>
                    <span class="porcentagem">10.20%</span>
                    <p class="descricao">Alto desempenho e sistemas</p>
                </div>
                <div class="item" data-posicao="5">
                    <h3 class="nome">TypeScript</h3>
                    <span class="porcentagem">8.59%</span>
                    <p class="descricao">JavaScript com tipos estaticos</p>
                </div>
            </div>
        </body>
        </html>
        """)

        # Extrair todos os itens
        itens = page.query_selector_all(".item")
        ranking = []

        for item in itens:
            posicao = item.get_attribute("data-posicao")
            nome = item.query_selector(".nome").inner_text()
            porcentagem = item.query_selector(".porcentagem").inner_text()
            descricao = item.query_selector(".descricao").inner_text()

            ranking.append({
                "posicao": int(posicao),
                "nome": nome,
                "porcentagem": porcentagem,
                "descricao": descricao,
            })

        # Mostrar ranking
        print("Ranking de Linguagens:")
        for lang in ranking:
            print(
                f"  {lang['posicao']}. {lang['nome']} "
                f"({lang['porcentagem']}) - {lang['descricao']}"
            )

        browser.close()


def scraping_multiplas_paginas():
    """Demonstra scraping de multiplas paginas com paginacao."""
    print("\n=== Web Scraping com Paginacao ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Simular paginas com paginacao
        paginas_html = [
            """
            <html><body>
                <h1>Pagina 1</h1>
                <ul class="produtos">
                    <li>Produto A - R$ 100</li>
                    <li>Produto B - R$ 200</li>
                    <li>Produto C - R$ 300</li>
                </ul>
            </body></html>
            """,
            """
            <html><body>
                <h1>Pagina 2</h1>
                <ul class="produtos">
                    <li>Produto D - R$ 400</li>
                    <li>Produto E - R$ 500</li>
                    <li>Produto F - R$ 600</li>
                </ul>
            </body></html>
            """,
            """
            <html><body>
                <h1>Pagina 3</h1>
                <ul class="produtos">
                    <li>Produto G - R$ 700</li>
                    <li>Produto H - R$ 800</li>
                </ul>
            </body></html>
            """,
        ]

        todos_produtos = []

        for i, html in enumerate(paginas_html, 1):
            print(f"Processando pagina {i}...")
            page.set_content(html)

            # Extrair produtos da pagina
            itens = page.query_selector_all(".produtos li")
            for item in itens:
                texto = item.inner_text()
                todos_produtos.append(texto)
                print(f"  Encontrado: {texto}")

        print(f"\nTotal de produtos coletados: {len(todos_produtos)}")

        browser.close()


if __name__ == "__main__":
    print("=" * 60)
    print("  EXEMPLO 04 - Web Scraping com Playwright")
    print("=" * 60)

    scraping_tabela()
    scraping_lista()
    scraping_multiplas_paginas()

    print("\n" + "=" * 60)
    print("  Exemplo concluido!")
    print("=" * 60)
