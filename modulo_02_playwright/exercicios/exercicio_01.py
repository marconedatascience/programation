"""
Modulo 02 - Exercicio 01: Navegar e Extrair Titulos
=====================================================
Objetivo: Navegue para 3 sites diferentes e extraia o titulo
de cada pagina.

Instrucoes:
1. Abra o navegador com Playwright
2. Navegue para os sites listados abaixo
3. Extraia o titulo de cada pagina
4. Salve os titulos em uma lista
5. Exiba os resultados

Execute: python modulo_02_playwright/exercicios/exercicio_01.py
"""

from playwright.sync_api import sync_playwright


def exercicio_extrair_titulos():
    """
    Exercicio: Navegar para diferentes sites e extrair seus titulos.

    Sites para visitar:
    - https://www.python.org
    - https://docs.python.org/3/
    - https://pypi.org
    """
    print("=== Exercicio 01: Extrair Titulos de Paginas ===\n")

    sites = [
        "https://www.python.org",
        "https://docs.python.org/3/",
        "https://pypi.org",
    ]

    resultados = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        for site in sites:
            print(f"Navegando para: {site}")
            try:
                page.goto(site, timeout=15000)
                titulo = page.title()
                url_final = page.url

                resultados.append({
                    "url_original": site,
                    "url_final": url_final,
                    "titulo": titulo,
                })
                print(f"  Titulo: {titulo}")
                print(f"  URL final: {url_final}\n")

            except Exception as e:
                print(f"  Erro ao acessar {site}: {e}\n")
                resultados.append({
                    "url_original": site,
                    "url_final": None,
                    "titulo": f"ERRO: {e}",
                })

        browser.close()

    # Resumo
    print("\n=== Resumo ===")
    print(f"Sites visitados: {len(sites)}")
    print(f"Titulos extraidos: {len([r for r in resultados if r['url_final']])}")

    for i, r in enumerate(resultados, 1):
        print(f"\n  {i}. {r['url_original']}")
        print(f"     Titulo: {r['titulo']}")

    return resultados


if __name__ == "__main__":
    exercicio_extrair_titulos()
