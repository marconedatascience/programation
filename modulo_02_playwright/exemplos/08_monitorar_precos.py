"""
Modulo 02 - Exemplo 08: Monitoramento de Precos
=================================================
Aprenda a monitorar precos de produtos em sites de e-commerce
e receber alertas quando o preco cair.

Execute: python modulo_02_playwright/exemplos/08_monitorar_precos.py
"""

import json
import os
from datetime import datetime

from playwright.sync_api import sync_playwright


def criar_pagina_ecommerce(page):
    """Cria uma pagina simulada de e-commerce."""
    page.set_content("""
    <html>
    <head>
        <style>
            body { font-family: Arial; margin: 20px; background: #f5f5f5; }
            .produto {
                background: white; border: 1px solid #ddd; padding: 20px;
                margin: 10px 0; border-radius: 8px; display: flex;
                justify-content: space-between; align-items: center;
            }
            .produto h3 { margin: 0; color: #333; }
            .preco { font-size: 24px; font-weight: bold; color: #e60000; }
            .preco-antigo {
                text-decoration: line-through; color: #999;
                font-size: 14px; margin-right: 10px;
            }
            .disponivel { color: green; }
            .indisponivel { color: red; }
        </style>
    </head>
    <body>
        <h1>Loja Virtual - Eletronicos</h1>

        <div class="produto" data-id="1">
            <div>
                <h3 class="nome">Notebook Gamer RTX 4060</h3>
                <span class="disponivel status">Em estoque</span>
            </div>
            <div>
                <span class="preco-antigo">R$ 7.999,00</span>
                <span class="preco">R$ 5.499,00</span>
            </div>
        </div>

        <div class="produto" data-id="2">
            <div>
                <h3 class="nome">Monitor Ultrawide 34"</h3>
                <span class="disponivel status">Em estoque</span>
            </div>
            <div>
                <span class="preco-antigo">R$ 3.200,00</span>
                <span class="preco">R$ 2.399,00</span>
            </div>
        </div>

        <div class="produto" data-id="3">
            <div>
                <h3 class="nome">Teclado Mecanico RGB</h3>
                <span class="disponivel status">Em estoque</span>
            </div>
            <div>
                <span class="preco">R$ 459,00</span>
            </div>
        </div>

        <div class="produto" data-id="4">
            <div>
                <h3 class="nome">Mouse Wireless Pro</h3>
                <span class="indisponivel status">Indisponivel</span>
            </div>
            <div>
                <span class="preco">R$ 299,00</span>
            </div>
        </div>

        <div class="produto" data-id="5">
            <div>
                <h3 class="nome">Headset 7.1 Surround</h3>
                <span class="disponivel status">Em estoque</span>
            </div>
            <div>
                <span class="preco-antigo">R$ 650,00</span>
                <span class="preco">R$ 389,00</span>
            </div>
        </div>
    </body>
    </html>
    """)


def extrair_precos():
    """Extrai precos de todos os produtos."""
    print("=== Extrair Precos ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        criar_pagina_ecommerce(page)

        produtos = page.query_selector_all(".produto")
        lista_produtos = []

        for produto in produtos:
            prod_id = produto.get_attribute("data-id")
            nome = produto.query_selector(".nome").inner_text()
            preco_atual = produto.query_selector(".preco").inner_text()

            preco_antigo_el = produto.query_selector(".preco-antigo")
            preco_antigo = preco_antigo_el.inner_text() if preco_antigo_el else None

            status = produto.query_selector(".status").inner_text()

            item = {
                "id": prod_id,
                "nome": nome,
                "preco_atual": preco_atual,
                "preco_antigo": preco_antigo,
                "status": status,
                "data_coleta": datetime.now().isoformat(),
            }
            lista_produtos.append(item)

        # Mostrar produtos
        print(f"{'Produto':<30} {'Preco Atual':<15} {'Preco Antigo':<15} {'Status'}")
        print("-" * 80)
        for prod in lista_produtos:
            antigo = prod["preco_antigo"] or "N/A"
            print(
                f"{prod['nome']:<30} {prod['preco_atual']:<15} "
                f"{antigo:<15} {prod['status']}"
            )

        browser.close()
        return lista_produtos


def monitorar_e_salvar():
    """Monitora precos e salva historico."""
    print("\n=== Monitorar e Salvar Historico ===\n")

    arquivo_historico = "historico_precos.json"

    # Carregar historico existente
    if os.path.exists(arquivo_historico):
        with open(arquivo_historico, "r", encoding="utf-8") as f:
            historico = json.load(f)
    else:
        historico = []

    # Coletar precos atuais
    produtos = extrair_precos()

    # Adicionar ao historico
    coleta = {
        "data": datetime.now().isoformat(),
        "produtos": produtos,
    }
    historico.append(coleta)

    # Salvar historico
    with open(arquivo_historico, "w", encoding="utf-8") as f:
        json.dump(historico, f, ensure_ascii=False, indent=2)

    print(f"\nHistorico salvo em '{arquivo_historico}'")
    print(f"Total de coletas: {len(historico)}")


def verificar_alertas():
    """Verifica se algum preco caiu abaixo do alvo."""
    print("\n=== Verificar Alertas de Preco ===\n")

    # Definir alertas (preco alvo para cada produto)
    alertas = {
        "Notebook Gamer RTX 4060": 5500.00,
        "Monitor Ultrawide 34\"": 2500.00,
        "Teclado Mecanico RGB": 400.00,
        "Mouse Wireless Pro": 250.00,
        "Headset 7.1 Surround": 400.00,
    }

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        criar_pagina_ecommerce(page)

        produtos = page.query_selector_all(".produto")

        print("Verificando alertas de preco...\n")

        for produto in produtos:
            nome = produto.query_selector(".nome").inner_text()
            preco_texto = produto.query_selector(".preco").inner_text()

            # Converter preco de texto para numero
            preco_valor = float(
                preco_texto.replace("R$", "")
                .replace(".", "")
                .replace(",", ".")
                .strip()
            )

            if nome in alertas:
                preco_alvo = alertas[nome]

                if preco_valor <= preco_alvo:
                    print(f"  ALERTA! {nome}")
                    print(f"    Preco atual: {preco_texto} (<= R$ {preco_alvo:,.2f})")
                    print("    COMPRAR AGORA!\n")
                else:
                    diferenca = preco_valor - preco_alvo
                    print(f"  {nome}")
                    print(f"    Preco atual: {preco_texto}")
                    print(
                        f"    Alvo: R$ {preco_alvo:,.2f} "
                        f"(falta R$ {diferenca:,.2f})\n"
                    )

        browser.close()


def gerar_relatorio_precos():
    """Gera um relatorio HTML com os precos coletados."""
    print("\n=== Gerar Relatorio de Precos ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        criar_pagina_ecommerce(page)

        produtos = page.query_selector_all(".produto")
        dados = []

        for produto in produtos:
            nome = produto.query_selector(".nome").inner_text()
            preco = produto.query_selector(".preco").inner_text()
            status = produto.query_selector(".status").inner_text()
            dados.append({"nome": nome, "preco": preco, "status": status})

        browser.close()

    # Gerar HTML do relatorio
    data_atual = datetime.now().strftime("%d/%m/%Y %H:%M")
    linhas_tabela = ""
    for d in dados:
        cor_status = "green" if "estoque" in d["status"].lower() else "red"
        linhas_tabela += f"""
            <tr>
                <td>{d['nome']}</td>
                <td>{d['preco']}</td>
                <td style="color: {cor_status}">{d['status']}</td>
            </tr>
        """

    html_relatorio = f"""
    <html>
    <head>
        <style>
            body {{ font-family: Arial; margin: 30px; }}
            h1 {{ color: #333; }}
            table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
            th {{ background: #4CAF50; color: white; padding: 12px; text-align: left; }}
            td {{ padding: 10px; border-bottom: 1px solid #ddd; }}
            .footer {{ color: #999; margin-top: 20px; font-size: 12px; }}
        </style>
    </head>
    <body>
        <h1>Relatorio de Monitoramento de Precos</h1>
        <p>Data da coleta: {data_atual}</p>
        <table>
            <tr><th>Produto</th><th>Preco</th><th>Disponibilidade</th></tr>
            {linhas_tabela}
        </table>
        <p class="footer">
            Relatorio gerado automaticamente por Playwright
        </p>
    </body>
    </html>
    """

    with open("relatorio_precos.html", "w", encoding="utf-8") as f:
        f.write(html_relatorio)

    print("Relatorio gerado: relatorio_precos.html")
    print(f"Data: {data_atual}")
    print(f"Total de produtos: {len(dados)}")


if __name__ == "__main__":
    print("=" * 60)
    print("  EXEMPLO 08 - Monitoramento de Precos")
    print("=" * 60)

    monitorar_e_salvar()
    verificar_alertas()
    gerar_relatorio_precos()

    print("\n" + "=" * 60)
    print("  Exemplo concluido!")
    print("=" * 60)
