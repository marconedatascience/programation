"""
Modulo 02 - Exercicio 03: Extrair Dados de Tabela HTML
=======================================================
Objetivo: Extrair dados de uma tabela HTML complexa e
exportar para diferentes formatos.

Instrucoes:
1. Acesse a pagina com a tabela de dados
2. Extraia todos os dados da tabela
3. Calcule totais e medias
4. Exporte para JSON e CSV

Execute: python modulo_02_playwright/exercicios/exercicio_03.py
"""

import csv
import json

from playwright.sync_api import sync_playwright


def exercicio_extrair_tabela():
    """
    Exercicio: Extrair dados de tabela e exportar para JSON e CSV.
    """
    print("=== Exercicio 03: Extrair Dados de Tabela ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Criar pagina com tabela complexa
        page.set_content("""
        <html>
        <head>
            <style>
                body { font-family: Arial; margin: 20px; }
                table { border-collapse: collapse; width: 100%; }
                th { background: #2196F3; color: white; padding: 12px;
                     text-align: left; }
                td { padding: 10px; border-bottom: 1px solid #ddd; }
                tr:hover { background: #f5f5f5; }
                .numero { text-align: right; }
            </style>
        </head>
        <body>
            <h1>Relatorio de Vendas por Regiao - 2024</h1>
            <table id="vendas-regiao">
                <thead>
                    <tr>
                        <th>Regiao</th>
                        <th>Vendedor</th>
                        <th>Produto</th>
                        <th class="numero">Quantidade</th>
                        <th class="numero">Valor Unitario</th>
                        <th class="numero">Total</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td>Sudeste</td><td>Carlos Lima</td>
                        <td>Software ERP</td>
                        <td class="numero">12</td>
                        <td class="numero">R$ 5.000,00</td>
                        <td class="numero">R$ 60.000,00</td>
                    </tr>
                    <tr>
                        <td>Sudeste</td><td>Ana Costa</td>
                        <td>Consultoria</td>
                        <td class="numero">8</td>
                        <td class="numero">R$ 3.500,00</td>
                        <td class="numero">R$ 28.000,00</td>
                    </tr>
                    <tr>
                        <td>Sul</td><td>Pedro Santos</td>
                        <td>Software ERP</td>
                        <td class="numero">6</td>
                        <td class="numero">R$ 5.000,00</td>
                        <td class="numero">R$ 30.000,00</td>
                    </tr>
                    <tr>
                        <td>Sul</td><td>Maria Alves</td>
                        <td>Treinamento</td>
                        <td class="numero">15</td>
                        <td class="numero">R$ 1.200,00</td>
                        <td class="numero">R$ 18.000,00</td>
                    </tr>
                    <tr>
                        <td>Nordeste</td><td>Joao Souza</td>
                        <td>Software ERP</td>
                        <td class="numero">4</td>
                        <td class="numero">R$ 5.000,00</td>
                        <td class="numero">R$ 20.000,00</td>
                    </tr>
                    <tr>
                        <td>Nordeste</td><td>Lucia Ferreira</td>
                        <td>Suporte Anual</td>
                        <td class="numero">20</td>
                        <td class="numero">R$ 800,00</td>
                        <td class="numero">R$ 16.000,00</td>
                    </tr>
                    <tr>
                        <td>Norte</td><td>Roberto Dias</td>
                        <td>Consultoria</td>
                        <td class="numero">3</td>
                        <td class="numero">R$ 3.500,00</td>
                        <td class="numero">R$ 10.500,00</td>
                    </tr>
                    <tr>
                        <td>Centro-Oeste</td><td>Fernanda Ramos</td>
                        <td>Treinamento</td>
                        <td class="numero">10</td>
                        <td class="numero">R$ 1.200,00</td>
                        <td class="numero">R$ 12.000,00</td>
                    </tr>
                </tbody>
            </table>
        </body>
        </html>
        """)

        # Extrair cabecalhos
        cabecalhos = page.query_selector_all("#vendas-regiao thead th")
        nomes_colunas = [th.inner_text() for th in cabecalhos]
        print(f"Colunas encontradas: {nomes_colunas}\n")

        # Extrair dados
        linhas = page.query_selector_all("#vendas-regiao tbody tr")
        dados = []

        for linha in linhas:
            celulas = linha.query_selector_all("td")
            valores = [celula.inner_text() for celula in celulas]
            registro = dict(zip(nomes_colunas, valores))
            dados.append(registro)

        # Mostrar dados
        print("Dados extraidos:")
        for d in dados:
            print(
                f"  {d['Regiao']:<15} {d['Vendedor']:<20} "
                f"{d['Produto']:<15} {d['Total']}"
            )

        # Calcular totais por regiao
        print("\n--- Totais por Regiao ---")
        totais_regiao = {}
        for d in dados:
            regiao = d["Regiao"]
            total_str = d["Total"]
            total_num = float(
                total_str.replace("R$", "")
                .replace(".", "")
                .replace(",", ".")
                .strip()
            )
            totais_regiao[regiao] = totais_regiao.get(regiao, 0) + total_num

        for regiao, total in sorted(
            totais_regiao.items(), key=lambda x: x[1], reverse=True
        ):
            print(f"  {regiao:<15} R$ {total:>12,.2f}")

        total_geral = sum(totais_regiao.values())
        print(f"  {'TOTAL':<15} R$ {total_geral:>12,.2f}")

        # Exportar para JSON
        with open("vendas_regiao.json", "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=2)
        print("\nDados exportados para: vendas_regiao.json")

        # Exportar para CSV
        with open("vendas_regiao.csv", "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=nomes_colunas)
            writer.writeheader()
            writer.writerows(dados)
        print("Dados exportados para: vendas_regiao.csv")

        browser.close()


if __name__ == "__main__":
    exercicio_extrair_tabela()
