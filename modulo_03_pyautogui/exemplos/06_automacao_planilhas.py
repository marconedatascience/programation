"""
Modulo 03 - Exemplo 06: Automacao de Planilhas Excel
=====================================================
Aprenda a criar, ler e manipular planilhas Excel
automaticamente usando openpyxl.

Execute: python modulo_03_pyautogui/exemplos/06_automacao_planilhas.py
"""

import os

from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter


def criar_planilha_vendas():
    """Cria uma planilha de vendas com formatacao."""
    print("=== Criar Planilha de Vendas ===\n")

    wb = Workbook()
    ws = wb.active
    ws.title = "Vendas 2024"

    # Estilos
    titulo_font = Font(name="Arial", size=14, bold=True, color="FFFFFF")
    cabecalho_font = Font(name="Arial", size=11, bold=True, color="FFFFFF")
    cabecalho_fill = PatternFill(
        start_color="4472C4", end_color="4472C4", fill_type="solid"
    )
    titulo_fill = PatternFill(
        start_color="2F5496", end_color="2F5496", fill_type="solid"
    )
    borda = Border(
        left=Side(style="thin"),
        right=Side(style="thin"),
        top=Side(style="thin"),
        bottom=Side(style="thin"),
    )

    # Titulo
    ws.merge_cells("A1:F1")
    ws["A1"] = "Relatorio de Vendas - 2024"
    ws["A1"].font = titulo_font
    ws["A1"].fill = titulo_fill
    ws["A1"].alignment = Alignment(horizontal="center")

    # Cabecalhos
    cabecalhos = ["Mes", "Vendedor", "Produto", "Quantidade", "Valor Unit.", "Total"]
    for col, cab in enumerate(cabecalhos, 1):
        celula = ws.cell(row=3, column=col, value=cab)
        celula.font = cabecalho_font
        celula.fill = cabecalho_fill
        celula.alignment = Alignment(horizontal="center")
        celula.border = borda

    # Dados
    dados = [
        ("Janeiro", "Carlos", "Software ERP", 5, 5000),
        ("Janeiro", "Ana", "Consultoria", 3, 3500),
        ("Fevereiro", "Carlos", "Software ERP", 8, 5000),
        ("Fevereiro", "Maria", "Treinamento", 10, 1200),
        ("Marco", "Ana", "Consultoria", 6, 3500),
        ("Marco", "Pedro", "Suporte", 15, 800),
        ("Abril", "Carlos", "Software ERP", 4, 5000),
        ("Abril", "Maria", "Treinamento", 7, 1200),
        ("Maio", "Ana", "Consultoria", 5, 3500),
        ("Maio", "Pedro", "Suporte", 12, 800),
        ("Junho", "Carlos", "Software ERP", 10, 5000),
        ("Junho", "Maria", "Treinamento", 8, 1200),
    ]

    # Cores alternadas para linhas
    cor_clara = PatternFill(start_color="D6E4F0", end_color="D6E4F0", fill_type="solid")

    for i, (mes, vendedor, produto, qtd, valor) in enumerate(dados):
        linha = i + 4
        total = qtd * valor

        ws.cell(row=linha, column=1, value=mes)
        ws.cell(row=linha, column=2, value=vendedor)
        ws.cell(row=linha, column=3, value=produto)
        ws.cell(row=linha, column=4, value=qtd)
        ws.cell(row=linha, column=5, value=valor)
        ws.cell(row=linha, column=6, value=total)

        # Formatacao
        for col in range(1, 7):
            celula = ws.cell(row=linha, column=col)
            celula.border = borda
            if i % 2 == 0:
                celula.fill = cor_clara

        # Formato monetario
        ws.cell(row=linha, column=5).number_format = 'R$ #,##0.00'
        ws.cell(row=linha, column=6).number_format = 'R$ #,##0.00'

    # Linha de total
    ultima_linha = len(dados) + 4
    ws.cell(row=ultima_linha, column=3, value="TOTAL GERAL")
    ws.cell(row=ultima_linha, column=3).font = Font(bold=True)

    ws.cell(
        row=ultima_linha,
        column=6,
        value=f"=SUM(F4:F{ultima_linha - 1})"
    )
    ws.cell(row=ultima_linha, column=6).font = Font(bold=True, size=12)
    ws.cell(row=ultima_linha, column=6).number_format = 'R$ #,##0.00'

    # Ajustar largura das colunas
    larguras = {"A": 12, "B": 15, "C": 18, "D": 12, "E": 14, "F": 16}
    for col, largura in larguras.items():
        ws.column_dimensions[col].width = largura

    # Salvar
    nome_arquivo = "relatorio_vendas.xlsx"
    wb.save(nome_arquivo)
    print(f"Planilha criada: {nome_arquivo}")
    print(f"Total de registros: {len(dados)}")

    return nome_arquivo


def criar_planilha_com_grafico():
    """Cria uma planilha com grafico de barras."""
    print("\n=== Planilha com Grafico ===\n")

    wb = Workbook()
    ws = wb.active
    ws.title = "Vendas por Mes"

    # Dados resumidos
    meses = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun",
             "Jul", "Ago", "Set", "Out", "Nov", "Dez"]
    vendas = [45000, 52000, 48000, 55000, 61000, 58000,
              63000, 67000, 59000, 72000, 68000, 75000]
    metas = [50000, 50000, 50000, 55000, 55000, 55000,
             60000, 60000, 60000, 65000, 65000, 65000]

    # Cabecalhos
    ws["A1"] = "Mes"
    ws["B1"] = "Vendas (R$)"
    ws["C1"] = "Meta (R$)"

    cabecalho_font = Font(bold=True)
    for col in range(1, 4):
        ws.cell(row=1, column=col).font = cabecalho_font

    # Dados
    for i, (mes, venda, meta) in enumerate(zip(meses, vendas, metas), 2):
        ws.cell(row=i, column=1, value=mes)
        ws.cell(row=i, column=2, value=venda)
        ws.cell(row=i, column=3, value=meta)
        ws.cell(row=i, column=2).number_format = 'R$ #,##0'
        ws.cell(row=i, column=3).number_format = 'R$ #,##0'

    # Criar grafico de barras
    chart = BarChart()
    chart.type = "col"
    chart.title = "Vendas vs Meta - 2024"
    chart.y_axis.title = "Valor (R$)"
    chart.x_axis.title = "Mes"
    chart.style = 10

    # Dados do grafico
    data = Reference(ws, min_col=2, max_col=3, min_row=1, max_row=13)
    categorias = Reference(ws, min_col=1, min_row=2, max_row=13)

    chart.add_data(data, titles_from_data=True)
    chart.set_categories(categorias)
    chart.shape = 4
    chart.width = 20
    chart.height = 12

    ws.add_chart(chart, "E2")

    # Salvar
    nome_arquivo = "vendas_grafico.xlsx"
    wb.save(nome_arquivo)
    print(f"Planilha com grafico criada: {nome_arquivo}")

    return nome_arquivo


def ler_e_processar_planilha(nome_arquivo):
    """Le e processa dados de uma planilha existente."""
    print(f"\n=== Ler e Processar: {nome_arquivo} ===\n")

    from openpyxl import load_workbook

    wb = load_workbook(nome_arquivo)
    ws = wb.active

    print(f"Planilha: {ws.title}")
    print(f"Dimensoes: {ws.dimensions}")
    print(f"Linhas: {ws.max_row}, Colunas: {ws.max_column}")
    print()

    # Ler cabecalhos
    cabecalhos = []
    for col in range(1, ws.max_column + 1):
        valor = ws.cell(row=3, column=col).value
        if valor:
            cabecalhos.append(valor)

    if cabecalhos:
        print(f"Cabecalhos: {cabecalhos}")

    # Ler dados
    print("\nDados da planilha:")
    for linha in range(4, ws.max_row + 1):
        valores = []
        for col in range(1, ws.max_column + 1):
            valor = ws.cell(row=linha, column=col).value
            if valor is not None:
                valores.append(str(valor))

        if valores and any(v.strip() for v in valores):
            print(f"  Linha {linha}: {' | '.join(valores)}")

    wb.close()


def criar_multiplas_abas():
    """Cria planilha com multiplas abas."""
    print("\n=== Planilha com Multiplas Abas ===\n")

    wb = Workbook()

    # Remover aba padrao
    wb.remove(wb.active)

    departamentos = {
        "Vendas": [
            ("Funcionario", "Meta", "Realizado"),
            ("Carlos", 50000, 55000),
            ("Ana", 45000, 48000),
            ("Pedro", 40000, 38000),
        ],
        "Marketing": [
            ("Campanha", "Investimento", "Retorno"),
            ("Google Ads", 5000, 15000),
            ("Facebook", 3000, 8000),
            ("Email", 1000, 6000),
        ],
        "RH": [
            ("Funcionario", "Departamento", "Salario"),
            ("Carlos", "Vendas", 8000),
            ("Ana", "Vendas", 7500),
            ("Joao", "Marketing", 6500),
            ("Maria", "RH", 7000),
        ],
    }

    cabecalho_fill = PatternFill(
        start_color="4472C4", end_color="4472C4", fill_type="solid"
    )
    cabecalho_font = Font(bold=True, color="FFFFFF")

    for nome_aba, dados in departamentos.items():
        ws = wb.create_sheet(title=nome_aba)

        for i, linha in enumerate(dados):
            for j, valor in enumerate(linha):
                celula = ws.cell(row=i + 1, column=j + 1, value=valor)
                if i == 0:
                    celula.fill = cabecalho_fill
                    celula.font = cabecalho_font

        # Ajustar largura
        for col in range(1, len(dados[0]) + 1):
            ws.column_dimensions[get_column_letter(col)].width = 18

        print(f"  Aba '{nome_aba}': {len(dados) - 1} registros")

    nome_arquivo = "departamentos.xlsx"
    wb.save(nome_arquivo)
    print(f"\nPlanilha criada: {nome_arquivo}")
    print(f"Total de abas: {len(departamentos)}")

    return nome_arquivo


def main():
    """Executa todas as demonstracoes."""
    print("=" * 60)
    print("  EXEMPLO 06 - Automacao de Planilhas Excel")
    print("=" * 60)
    print()

    # Criar planilha de vendas
    arquivo_vendas = criar_planilha_vendas()

    # Criar planilha com grafico
    criar_planilha_com_grafico()

    # Ler planilha criada
    ler_e_processar_planilha(arquivo_vendas)

    # Criar planilha com multiplas abas
    criar_multiplas_abas()

    # Limpar arquivos
    print("\nArquivos criados:")
    for arq in ["relatorio_vendas.xlsx", "vendas_grafico.xlsx", "departamentos.xlsx"]:
        if os.path.exists(arq):
            tamanho = os.path.getsize(arq)
            print(f"  - {arq} ({tamanho:,} bytes)")

    print("\n" + "=" * 60)
    print("  Exemplo concluido!")
    print("=" * 60)


if __name__ == "__main__":
    main()
