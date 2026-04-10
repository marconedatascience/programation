"""
Projeto 02: Preenchimento Automatico de Formularios Web
========================================================
Automatiza o preenchimento de formularios web a partir
de dados em planilha Excel.

Caso de uso: Cadastrar multiplos registros em um sistema
web sem precisar digitar manualmente.

Execute:
  python modulo_04_projetos_praticos/\
    projeto_02_automacao_formularios/preencher_formularios.py
"""

import json
import os
from datetime import datetime

from openpyxl import Workbook
from playwright.sync_api import sync_playwright

# Diretorio do projeto
DIRETORIO_PROJETO = "modulo_04_projetos_praticos/projeto_02_automacao_formularios"


def criar_planilha_dados():
    """Cria planilha Excel com dados para preenchimento."""
    print("[1/5] Criando planilha com dados de exemplo...")

    wb = Workbook()
    ws = wb.active
    ws.title = "Cadastros"

    # Cabecalhos
    cabecalhos = ["Nome", "Email", "Telefone", "Empresa", "Cargo", "Cidade"]
    for col, cab in enumerate(cabecalhos, 1):
        ws.cell(row=1, column=col, value=cab)

    # Dados de exemplo
    dados = [
        ("Ana Silva", "ana@empresa.com", "(11) 91111-1111",
         "Tech Corp", "Desenvolvedora", "Sao Paulo"),
        ("Bruno Costa", "bruno@startup.com", "(21) 92222-2222",
         "StartupXYZ", "CTO", "Rio de Janeiro"),
        ("Carla Santos", "carla@dados.com", "(31) 93333-3333",
         "DataCo", "Analista de Dados", "Belo Horizonte"),
        ("Daniel Oliveira", "daniel@web.com", "(41) 94444-4444",
         "WebDev", "Frontend Dev", "Curitiba"),
        ("Elena Ferreira", "elena@ai.com", "(51) 95555-5555",
         "AI Solutions", "ML Engineer", "Porto Alegre"),
        ("Fernando Lima", "fernando@cloud.com", "(61) 96666-6666",
         "CloudTech", "DevOps", "Brasilia"),
        ("Gabriela Rocha", "gabi@design.com", "(71) 97777-7777",
         "DesignHub", "UX Designer", "Salvador"),
        ("Henrique Alves", "henrique@sec.com", "(81) 98888-8888",
         "SecureTech", "Security Analyst", "Recife"),
    ]

    for i, linha in enumerate(dados, 2):
        for j, valor in enumerate(linha, 1):
            ws.cell(row=i, column=j, value=valor)

    caminho = os.path.join(DIRETORIO_PROJETO, "dados_cadastro.xlsx")
    wb.save(caminho)
    print(f"  Planilha criada: {caminho}")
    print(f"  Total de registros: {len(dados)}")

    return caminho, cabecalhos, dados


def ler_planilha(caminho):
    """Le dados da planilha Excel."""
    from openpyxl import load_workbook

    wb = load_workbook(caminho)
    ws = wb.active

    # Ler cabecalhos
    cabecalhos = []
    for col in range(1, ws.max_column + 1):
        cabecalhos.append(ws.cell(row=1, column=col).value)

    # Ler dados
    dados = []
    for linha in range(2, ws.max_row + 1):
        registro = {}
        for col, cab in enumerate(cabecalhos, 1):
            registro[cab] = ws.cell(row=linha, column=col).value
        if any(registro.values()):
            dados.append(registro)

    wb.close()
    return dados


def criar_formulario_html():
    """Retorna o HTML do formulario para preenchimento."""
    return """
    <html>
    <head>
        <style>
            body { font-family: Arial; max-width: 600px; margin: 40px auto;
                   padding: 20px; background: #f5f5f5; }
            .container { background: white; padding: 30px; border-radius: 8px;
                        box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
            h1 { color: #333; text-align: center; }
            .form-group { margin: 15px 0; }
            label { display: block; margin-bottom: 5px; font-weight: bold;
                   color: #555; }
            input, select { width: 100%; padding: 10px; border: 1px solid #ddd;
                           border-radius: 4px; box-sizing: border-box;
                           font-size: 14px; }
            button { width: 100%; padding: 12px; background: #4CAF50;
                    color: white; border: none; border-radius: 4px;
                    font-size: 16px; cursor: pointer; margin-top: 10px; }
            button:hover { background: #45a049; }
            .sucesso { background: #e8f5e9; color: #2e7d32; padding: 15px;
                      border-radius: 4px; margin-top: 15px; text-align: center;
                      display: none; }
            .contador { text-align: center; color: #999; margin-top: 10px; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Sistema de Cadastro</h1>
            <form id="cadastroForm">
                <div class="form-group">
                    <label for="nome">Nome Completo:</label>
                    <input type="text" id="nome" name="nome" required>
                </div>
                <div class="form-group">
                    <label for="email">E-mail:</label>
                    <input type="email" id="email" name="email" required>
                </div>
                <div class="form-group">
                    <label for="telefone">Telefone:</label>
                    <input type="tel" id="telefone" name="telefone">
                </div>
                <div class="form-group">
                    <label for="empresa">Empresa:</label>
                    <input type="text" id="empresa" name="empresa">
                </div>
                <div class="form-group">
                    <label for="cargo">Cargo:</label>
                    <input type="text" id="cargo" name="cargo">
                </div>
                <div class="form-group">
                    <label for="cidade">Cidade:</label>
                    <input type="text" id="cidade" name="cidade">
                </div>
                <button type="submit">Cadastrar</button>
            </form>
            <div class="sucesso" id="sucesso">
                Cadastro realizado com sucesso!
            </div>
            <div class="contador" id="contador">
                Total de cadastros: <span id="total">0</span>
            </div>
        </div>
        <script>
            let totalCadastros = 0;
            const cadastros = [];
            document.getElementById('cadastroForm').addEventListener('submit', (e) => {
                e.preventDefault();
                const form = e.target;
                const dados = Object.fromEntries(new FormData(form));
                cadastros.push(dados);
                totalCadastros++;
                document.getElementById('total').textContent = totalCadastros;
                document.getElementById('sucesso').style.display = 'block';
                form.reset();
                setTimeout(() => {
                    document.getElementById('sucesso').style.display = 'none';
                }, 2000);
            });
        </script>
    </body>
    </html>
    """


def preencher_formulario(page, registro, numero):
    """Preenche um formulario com os dados de um registro."""
    mapeamento = {
        "Nome": "#nome",
        "Email": "#email",
        "Telefone": "#telefone",
        "Empresa": "#empresa",
        "Cargo": "#cargo",
        "Cidade": "#cidade",
    }

    for campo, seletor in mapeamento.items():
        valor = registro.get(campo, "")
        if valor:
            page.fill(seletor, str(valor))

    # Enviar formulario
    page.click('button[type="submit"]')

    # Esperar confirmacao
    page.wait_for_selector("#sucesso", state="visible", timeout=5000)

    return True


def main():
    """Executa o preenchimento automatico de formularios."""
    print("=" * 60)
    print("  PROJETO 02 - Preenchimento Automatico de Formularios")
    print("=" * 60)
    print()

    os.makedirs(DIRETORIO_PROJETO, exist_ok=True)

    # Criar planilha de dados
    caminho_planilha, _, _ = criar_planilha_dados()

    # Ler dados da planilha
    print("\n[2/5] Lendo dados da planilha...")
    dados = ler_planilha(caminho_planilha)
    print(f"  {len(dados)} registros encontrados")

    # Iniciar automacao
    print("\n[3/5] Iniciando automacao com Playwright...")

    resultados = {
        "sucesso": 0,
        "erro": 0,
        "detalhes": [],
    }

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Carregar formulario
        page.set_content(criar_formulario_html())

        print("\n[4/5] Preenchendo formularios...\n")

        for i, registro in enumerate(dados, 1):
            try:
                print(f"  [{i}/{len(dados)}] {registro['Nome']}...", end=" ")

                sucesso = preencher_formulario(page, registro, i)

                if sucesso:
                    print("OK")
                    resultados["sucesso"] += 1
                    resultados["detalhes"].append({
                        "registro": i,
                        "nome": registro["Nome"],
                        "status": "sucesso",
                        "horario": datetime.now().isoformat(),
                    })

                # Recarregar formulario para o proximo
                page.set_content(criar_formulario_html())

            except Exception as e:
                print(f"ERRO: {e}")
                resultados["erro"] += 1
                resultados["detalhes"].append({
                    "registro": i,
                    "nome": registro.get("Nome", "N/A"),
                    "status": "erro",
                    "erro": str(e),
                    "horario": datetime.now().isoformat(),
                })
                # Recarregar formulario em caso de erro
                page.set_content(criar_formulario_html())

        browser.close()

    # Salvar relatorio
    print("\n[5/5] Gerando relatorio...")
    caminho_relatorio = os.path.join(DIRETORIO_PROJETO, "relatorio_preenchimento.json")
    with open(caminho_relatorio, "w", encoding="utf-8") as f:
        json.dump(resultados, f, ensure_ascii=False, indent=2)

    # Resumo
    print("\n" + "=" * 60)
    print("  RESUMO DO PROCESSAMENTO")
    print("=" * 60)
    print(f"  Total de registros: {len(dados)}")
    print(f"  Sucesso: {resultados['sucesso']}")
    print(f"  Erros: {resultados['erro']}")
    print(f"  Taxa de sucesso: {resultados['sucesso']/len(dados)*100:.1f}%")
    print(f"  Relatorio: {caminho_relatorio}")
    print("=" * 60)


if __name__ == "__main__":
    main()
