"""
Projeto 04: Gerador Automatico de Relatorios
==============================================
Coleta dados de paginas web e gera relatorios automaticos
em Excel (com graficos) e HTML.

Caso de uso: Gerar relatorios de vendas, KPIs ou metricas
automaticamente a partir de dados de sistemas web.

Execute:
  python modulo_04_projetos_praticos/\
    projeto_04_relatorios_automaticos/gerador_relatorios.py
"""

import os
from datetime import datetime

from openpyxl import Workbook
from openpyxl.chart import BarChart, PieChart, Reference
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from playwright.sync_api import sync_playwright

# Diretorio de saida
DIRETORIO_SAIDA = (
    "modulo_04_projetos_praticos/projeto_04_relatorios_automaticos/relatorios"
)


def coletar_dados_web():
    """Coleta dados de um dashboard web simulado."""
    print("[1/5] Coletando dados da web...")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Dashboard simulado
        page.set_content("""
        <html>
        <body>
            <div id="dashboard">
                <div class="kpi" data-nome="Receita Total" data-valor="285000"
                     data-unidade="R$"></div>
                <div class="kpi" data-nome="Clientes Ativos" data-valor="1250"
                     data-unidade=""></div>
                <div class="kpi" data-nome="Ticket Medio" data-valor="228"
                     data-unidade="R$"></div>
                <div class="kpi" data-nome="NPS" data-valor="72"
                     data-unidade="pts"></div>
                <div class="kpi" data-nome="Churn Rate" data-valor="3.5"
                     data-unidade="%"></div>
                <div class="kpi" data-nome="MRR" data-valor="95000"
                     data-unidade="R$"></div>
            </div>

            <table id="vendas-mes">
                <tr><th>Mes</th><th>Vendas</th><th>Meta</th><th>Novos Clientes</th></tr>
                <tr><td>Jan</td><td>42000</td><td>40000</td><td>85</td></tr>
                <tr><td>Fev</td><td>38500</td><td>40000</td><td>72</td></tr>
                <tr><td>Mar</td><td>45200</td><td>42000</td><td>95</td></tr>
                <tr><td>Abr</td><td>48800</td><td>45000</td><td>110</td></tr>
                <tr><td>Mai</td><td>52300</td><td>48000</td><td>128</td></tr>
                <tr><td>Jun</td><td>58200</td><td>50000</td><td>145</td></tr>
            </table>

            <table id="vendas-produto">
                <tr><th>Produto</th><th>Vendas</th><th>Percentual</th></tr>
                <tr><td>Software ERP</td><td>120000</td><td>42.1</td></tr>
                <tr><td>Consultoria</td><td>65000</td><td>22.8</td></tr>
                <tr><td>Treinamento</td><td>48000</td><td>16.8</td></tr>
                <tr><td>Suporte</td><td>32000</td><td>11.2</td></tr>
                <tr><td>Customizacao</td><td>20000</td><td>7.0</td></tr>
            </table>

            <table id="vendas-regiao">
                <tr><th>Regiao</th><th>Vendas</th><th>Clientes</th></tr>
                <tr><td>Sudeste</td><td>142500</td><td>520</td></tr>
                <tr><td>Sul</td><td>57000</td><td>280</td></tr>
                <tr><td>Nordeste</td><td>42750</td><td>215</td></tr>
                <tr><td>Centro-Oeste</td><td>28500</td><td>145</td></tr>
                <tr><td>Norte</td><td>14250</td><td>90</td></tr>
            </table>
        </body>
        </html>
        """)

        # Extrair KPIs
        kpis = {}
        elementos_kpi = page.query_selector_all(".kpi")
        for el in elementos_kpi:
            nome = el.get_attribute("data-nome")
            valor = el.get_attribute("data-valor")
            unidade = el.get_attribute("data-unidade")
            kpis[nome] = {"valor": float(valor), "unidade": unidade}

        # Extrair vendas por mes
        vendas_mes = []
        linhas = page.query_selector_all("#vendas-mes tr")
        for linha in linhas[1:]:  # Pular cabecalho
            celulas = linha.query_selector_all("td")
            vendas_mes.append({
                "mes": celulas[0].inner_text(),
                "vendas": float(celulas[1].inner_text()),
                "meta": float(celulas[2].inner_text()),
                "novos_clientes": int(celulas[3].inner_text()),
            })

        # Extrair vendas por produto
        vendas_produto = []
        linhas = page.query_selector_all("#vendas-produto tr")
        for linha in linhas[1:]:
            celulas = linha.query_selector_all("td")
            vendas_produto.append({
                "produto": celulas[0].inner_text(),
                "vendas": float(celulas[1].inner_text()),
                "percentual": float(celulas[2].inner_text()),
            })

        # Extrair vendas por regiao
        vendas_regiao = []
        linhas = page.query_selector_all("#vendas-regiao tr")
        for linha in linhas[1:]:
            celulas = linha.query_selector_all("td")
            vendas_regiao.append({
                "regiao": celulas[0].inner_text(),
                "vendas": float(celulas[1].inner_text()),
                "clientes": int(celulas[2].inner_text()),
            })

        browser.close()

    print(f"  KPIs coletados: {len(kpis)}")
    print(f"  Meses de vendas: {len(vendas_mes)}")
    print(f"  Produtos: {len(vendas_produto)}")
    print(f"  Regioes: {len(vendas_regiao)}")

    return {
        "kpis": kpis,
        "vendas_mes": vendas_mes,
        "vendas_produto": vendas_produto,
        "vendas_regiao": vendas_regiao,
    }


def gerar_excel(dados):
    """Gera relatorio Excel com graficos."""
    print("\n[3/5] Gerando relatorio Excel...")

    wb = Workbook()

    # Estilos
    titulo_font = Font(name="Calibri", size=16, bold=True, color="FFFFFF")
    titulo_fill = PatternFill(
        start_color="2F5496", end_color="2F5496", fill_type="solid"
    )
    cab_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    cab_fill = PatternFill(
        start_color="4472C4", end_color="4472C4", fill_type="solid"
    )
    borda = Border(
        left=Side(style="thin"), right=Side(style="thin"),
        top=Side(style="thin"), bottom=Side(style="thin"),
    )
    positivo_fill = PatternFill(
        start_color="C6EFCE", end_color="C6EFCE", fill_type="solid"
    )
    negativo_fill = PatternFill(
        start_color="FFC7CE", end_color="FFC7CE", fill_type="solid"
    )

    # --- ABA 1: Resumo Executivo ---
    ws1 = wb.active
    ws1.title = "Resumo Executivo"

    # Titulo
    ws1.merge_cells("A1:D1")
    ws1["A1"] = f"Relatorio Executivo - {datetime.now().strftime('%B %Y')}"
    ws1["A1"].font = titulo_font
    ws1["A1"].fill = titulo_fill
    ws1["A1"].alignment = Alignment(horizontal="center")

    # KPIs
    ws1["A3"] = "Indicadores-Chave (KPIs)"
    ws1["A3"].font = Font(size=13, bold=True)

    row = 4
    ws1.cell(row=row, column=1, value="Indicador").font = cab_font
    ws1.cell(row=row, column=1).fill = cab_fill
    ws1.cell(row=row, column=2, value="Valor").font = cab_font
    ws1.cell(row=row, column=2).fill = cab_fill

    row = 5
    for nome, info in dados["kpis"].items():
        ws1.cell(row=row, column=1, value=nome)
        if info["unidade"] == "R$":
            ws1.cell(row=row, column=2, value=info["valor"])
            ws1.cell(row=row, column=2).number_format = 'R$ #,##0.00'
        elif info["unidade"] == "%":
            ws1.cell(row=row, column=2, value=f"{info['valor']}%")
        else:
            ws1.cell(row=row, column=2, value=info["valor"])

        for col in range(1, 3):
            ws1.cell(row=row, column=col).border = borda
        row += 1

    ws1.column_dimensions["A"].width = 22
    ws1.column_dimensions["B"].width = 18

    # --- ABA 2: Vendas por Mes ---
    ws2 = wb.create_sheet("Vendas Mensais")

    ws2.merge_cells("A1:E1")
    ws2["A1"] = "Vendas Mensais - 2024"
    ws2["A1"].font = titulo_font
    ws2["A1"].fill = titulo_fill
    ws2["A1"].alignment = Alignment(horizontal="center")

    cabecalhos_mes = ["Mes", "Vendas (R$)", "Meta (R$)", "Diferenca", "Novos Clientes"]
    for col, cab in enumerate(cabecalhos_mes, 1):
        c = ws2.cell(row=3, column=col, value=cab)
        c.font = cab_font
        c.fill = cab_fill
        c.border = borda

    for i, vm in enumerate(dados["vendas_mes"]):
        row = i + 4
        diferenca = vm["vendas"] - vm["meta"]

        ws2.cell(row=row, column=1, value=vm["mes"])
        ws2.cell(row=row, column=2, value=vm["vendas"])
        ws2.cell(row=row, column=3, value=vm["meta"])
        ws2.cell(row=row, column=4, value=diferenca)
        ws2.cell(row=row, column=5, value=vm["novos_clientes"])

        ws2.cell(row=row, column=2).number_format = 'R$ #,##0'
        ws2.cell(row=row, column=3).number_format = 'R$ #,##0'
        ws2.cell(row=row, column=4).number_format = 'R$ #,##0'

        # Destacar positivo/negativo
        if diferenca >= 0:
            ws2.cell(row=row, column=4).fill = positivo_fill
        else:
            ws2.cell(row=row, column=4).fill = negativo_fill

        for col in range(1, 6):
            ws2.cell(row=row, column=col).border = borda

    for col in range(1, 6):
        ws2.column_dimensions[get_column_letter(col)].width = 16

    # Grafico de barras - Vendas vs Meta
    chart = BarChart()
    chart.type = "col"
    chart.title = "Vendas vs Meta"
    chart.y_axis.title = "Valor (R$)"
    chart.style = 10

    data_ref = Reference(ws2, min_col=2, max_col=3, min_row=3, max_row=9)
    cats = Reference(ws2, min_col=1, min_row=4, max_row=9)
    chart.add_data(data_ref, titles_from_data=True)
    chart.set_categories(cats)
    chart.width = 18
    chart.height = 12
    ws2.add_chart(chart, "A12")

    # --- ABA 3: Vendas por Produto ---
    ws3 = wb.create_sheet("Por Produto")

    ws3.merge_cells("A1:C1")
    ws3["A1"] = "Vendas por Produto"
    ws3["A1"].font = titulo_font
    ws3["A1"].fill = titulo_fill
    ws3["A1"].alignment = Alignment(horizontal="center")

    cabecalhos_prod = ["Produto", "Vendas (R$)", "Percentual"]
    for col, cab in enumerate(cabecalhos_prod, 1):
        c = ws3.cell(row=3, column=col, value=cab)
        c.font = cab_font
        c.fill = cab_fill
        c.border = borda

    for i, vp in enumerate(dados["vendas_produto"]):
        row = i + 4
        ws3.cell(row=row, column=1, value=vp["produto"])
        ws3.cell(row=row, column=2, value=vp["vendas"])
        ws3.cell(row=row, column=3, value=vp["percentual"] / 100)

        ws3.cell(row=row, column=2).number_format = 'R$ #,##0'
        ws3.cell(row=row, column=3).number_format = '0.0%'

        for col in range(1, 4):
            ws3.cell(row=row, column=col).border = borda

    ws3.column_dimensions["A"].width = 20
    ws3.column_dimensions["B"].width = 16
    ws3.column_dimensions["C"].width = 14

    # Grafico de pizza
    pie = PieChart()
    pie.title = "Distribuicao por Produto"
    data_pie = Reference(ws3, min_col=2, min_row=3, max_row=8)
    cats_pie = Reference(ws3, min_col=1, min_row=4, max_row=8)
    pie.add_data(data_pie, titles_from_data=True)
    pie.set_categories(cats_pie)
    pie.width = 16
    pie.height = 12
    ws3.add_chart(pie, "A10")

    # Salvar
    caminho = os.path.join(DIRETORIO_SAIDA, "relatorio_completo.xlsx")
    wb.save(caminho)
    print(f"  Excel salvo: {caminho}")

    return caminho


def gerar_html(dados):
    """Gera relatorio HTML responsivo."""
    print("\n[4/5] Gerando relatorio HTML...")

    data_atual = datetime.now().strftime("%d/%m/%Y %H:%M")

    # KPIs HTML
    kpis_html = ""
    for nome, info in dados["kpis"].items():
        if info["unidade"] == "R$":
            valor_fmt = f"R$ {info['valor']:,.0f}"
        elif info["unidade"] == "%":
            valor_fmt = f"{info['valor']}%"
        elif info["unidade"] == "pts":
            valor_fmt = f"{info['valor']:.0f} pts"
        else:
            valor_fmt = f"{info['valor']:,.0f}"

        kpis_html += f"""
        <div class="kpi-card">
            <div class="kpi-valor">{valor_fmt}</div>
            <div class="kpi-nome">{nome}</div>
        </div>
        """

    # Tabela de vendas mensais
    vendas_html = ""
    for vm in dados["vendas_mes"]:
        diferenca = vm["vendas"] - vm["meta"]
        classe = "positivo" if diferenca >= 0 else "negativo"
        vendas_html += f"""
        <tr>
            <td>{vm['mes']}</td>
            <td>R$ {vm['vendas']:,.0f}</td>
            <td>R$ {vm['meta']:,.0f}</td>
            <td class="{classe}">R$ {diferenca:+,.0f}</td>
            <td>{vm['novos_clientes']}</td>
        </tr>
        """

    # Produtos HTML
    produtos_html = ""
    for vp in dados["vendas_produto"]:
        produtos_html += f"""
        <tr>
            <td>{vp['produto']}</td>
            <td>R$ {vp['vendas']:,.0f}</td>
            <td>
                <div class="barra-container">
                    <div class="barra" style="width: {vp['percentual']}%">
                        {vp['percentual']}%
                    </div>
                </div>
            </td>
        </tr>
        """

    # Regioes HTML
    regioes_html = ""
    for vr in dados["vendas_regiao"]:
        regioes_html += f"""
        <tr>
            <td>{vr['regiao']}</td>
            <td>R$ {vr['vendas']:,.0f}</td>
            <td>{vr['clientes']}</td>
        </tr>
        """

    html = f"""
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Relatorio Automatico</title>
        <style>
            * {{ box-sizing: border-box; margin: 0; padding: 0; }}
            body {{ font-family: 'Segoe UI', Arial; background: #f0f2f5; color: #333; }}
            .container {{ max-width: 1000px; margin: 0 auto; padding: 20px; }}
            .header {{ background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
                      color: white; padding: 30px; border-radius: 8px;
                      margin-bottom: 20px; }}
            .header h1 {{ font-size: 24px; margin-bottom: 5px; }}
            .header p {{ color: #a0a0c0; }}
            .kpi-grid {{ display: grid; grid-template-columns: repeat(3, 1fr);
                        gap: 15px; margin-bottom: 20px; }}
            .kpi-card {{ background: white; padding: 20px; border-radius: 8px;
                        box-shadow: 0 2px 5px rgba(0,0,0,0.1); text-align: center; }}
            .kpi-valor {{ font-size: 28px; font-weight: bold; color: #2F5496; }}
            .kpi-nome {{ color: #666; margin-top: 5px; font-size: 14px; }}
            .section {{ background: white; padding: 20px; border-radius: 8px;
                       box-shadow: 0 2px 5px rgba(0,0,0,0.1); margin-bottom: 20px; }}
            .section h2 {{ color: #1a1a2e; margin-bottom: 15px;
                          border-bottom: 2px solid #4472C4; padding-bottom: 8px; }}
            table {{ width: 100%; border-collapse: collapse; }}
            th {{ background: #4472C4; color: white; padding: 10px;
                 text-align: left; }}
            td {{ padding: 10px; border-bottom: 1px solid #eee; }}
            tr:hover {{ background: #f8f9fa; }}
            .positivo {{ color: #27ae60; font-weight: bold; }}
            .negativo {{ color: #e74c3c; font-weight: bold; }}
            .barra-container {{ background: #e9ecef; border-radius: 4px;
                               overflow: hidden; }}
            .barra {{ background: linear-gradient(90deg, #4472C4, #2F5496);
                     color: white; padding: 4px 8px; font-size: 12px;
                     min-width: 40px; text-align: right; }}
            .footer {{ text-align: center; color: #999; margin-top: 20px;
                      font-size: 12px; }}
            @media (max-width: 600px) {{
                .kpi-grid {{ grid-template-columns: repeat(2, 1fr); }}
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>Relatorio de Performance</h1>
                <p>Gerado automaticamente em {data_atual}</p>
            </div>

            <div class="kpi-grid">{kpis_html}</div>

            <div class="section">
                <h2>Vendas Mensais</h2>
                <table>
                    <tr><th>Mes</th><th>Vendas</th><th>Meta</th>
                        <th>Diferenca</th><th>Novos Clientes</th></tr>
                    {vendas_html}
                </table>
            </div>

            <div class="section">
                <h2>Vendas por Produto</h2>
                <table>
                    <tr><th>Produto</th><th>Vendas</th><th>Participacao</th></tr>
                    {produtos_html}
                </table>
            </div>

            <div class="section">
                <h2>Vendas por Regiao</h2>
                <table>
                    <tr><th>Regiao</th><th>Vendas</th><th>Clientes</th></tr>
                    {regioes_html}
                </table>
            </div>

            <p class="footer">
                Relatorio gerado automaticamente com Playwright + openpyxl |
                Curso de Automacao Python
            </p>
        </div>
    </body>
    </html>
    """

    caminho = os.path.join(DIRETORIO_SAIDA, "relatorio_performance.html")
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"  HTML salvo: {caminho}")
    return caminho


def main():
    """Executa o gerador de relatorios."""
    print("=" * 60)
    print("  PROJETO 04 - Gerador Automatico de Relatorios")
    print("=" * 60)
    print()

    # Criar diretorio de saida
    os.makedirs(DIRETORIO_SAIDA, exist_ok=True)

    # Coletar dados
    dados = coletar_dados_web()

    # Processar dados
    print("\n[2/5] Processando dados...")
    total_vendas = sum(vm["vendas"] for vm in dados["vendas_mes"])
    total_meta = sum(vm["meta"] for vm in dados["vendas_mes"])
    atingimento = (total_vendas / total_meta * 100) if total_meta else 0

    print(f"  Total de vendas: R$ {total_vendas:,.0f}")
    print(f"  Total de metas: R$ {total_meta:,.0f}")
    print(f"  Atingimento: {atingimento:.1f}%")

    # Gerar Excel
    arquivo_excel = gerar_excel(dados)

    # Gerar HTML
    arquivo_html = gerar_html(dados)

    # Resumo
    print("\n[5/5] Finalizando...")
    print("\n" + "=" * 60)
    print("  RELATORIO GERADO COM SUCESSO")
    print("=" * 60)
    print(f"  Data: {datetime.now().strftime('%d/%m/%Y %H:%M')}")
    print("\n  Arquivos gerados:")

    for arquivo in os.listdir(DIRETORIO_SAIDA):
        caminho = os.path.join(DIRETORIO_SAIDA, arquivo)
        tamanho = os.path.getsize(caminho)
        print(f"    - {arquivo} ({tamanho:,} bytes)")

    print(f"\n  Abra '{arquivo_html}' no navegador para ver o relatorio HTML.")
    print(f"  Abra '{arquivo_excel}' no Excel para ver o relatorio com graficos.")
    print("=" * 60)


if __name__ == "__main__":
    main()
