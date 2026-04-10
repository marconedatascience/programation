"""
Modulo 03 - Exemplo 05: Organizacao Automatica de Arquivos
============================================================
Aprenda a organizar arquivos automaticamente por tipo,
data ou tamanho usando Python (os, shutil) combinado com PyAutoGUI.

Execute: python modulo_03_pyautogui/exemplos/05_automacao_arquivos.py
"""

import os
import shutil
from datetime import datetime
from pathlib import Path

# Mapeamento de extensoes para categorias
CATEGORIAS = {
    "Imagens": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".ico"],
    "Documentos": [".pdf", ".doc", ".docx", ".txt", ".odt", ".rtf", ".tex"],
    "Planilhas": [".xls", ".xlsx", ".csv", ".ods"],
    "Apresentacoes": [".ppt", ".pptx", ".odp"],
    "Videos": [".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv", ".webm"],
    "Audio": [".mp3", ".wav", ".flac", ".aac", ".ogg", ".wma"],
    "Compactados": [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"],
    "Codigo": [".py", ".js", ".html", ".css", ".java", ".cpp", ".c", ".go", ".rs"],
    "Dados": [".json", ".xml", ".yaml", ".yml", ".sql", ".db"],
    "Executaveis": [".exe", ".msi", ".deb", ".rpm", ".dmg", ".app"],
}


def criar_arquivos_teste():
    """Cria arquivos de teste para demonstracao."""
    print("=== Criando Arquivos de Teste ===\n")

    pasta_teste = "pasta_bagunca"
    os.makedirs(pasta_teste, exist_ok=True)

    # Criar arquivos de exemplo
    arquivos = [
        "relatorio_vendas.pdf",
        "foto_ferias.jpg",
        "planilha_gastos.xlsx",
        "apresentacao.pptx",
        "video_tutorial.mp4",
        "musica.mp3",
        "backup.zip",
        "script.py",
        "dados.json",
        "notas.txt",
        "imagem_perfil.png",
        "contrato.docx",
        "orcamento.csv",
        "reuniao.mp4",
        "podcast.wav",
        "projeto.tar.gz",
        "index.html",
        "estilos.css",
        "config.yaml",
        "foto_documento.jpeg",
    ]

    for arquivo in arquivos:
        caminho = os.path.join(pasta_teste, arquivo)
        with open(caminho, "w") as f:
            f.write(f"Arquivo de teste: {arquivo}")

    print(f"Criados {len(arquivos)} arquivos em '{pasta_teste}/'")
    print(f"Arquivos: {', '.join(arquivos[:5])}...")
    return pasta_teste


def organizar_por_tipo(pasta_origem):
    """Organiza arquivos por tipo/extensao."""
    print("\n=== Organizar por Tipo ===\n")

    pasta_destino = "pasta_organizada"
    os.makedirs(pasta_destino, exist_ok=True)

    arquivos_movidos = 0
    arquivos_nao_classificados = []

    for arquivo in os.listdir(pasta_origem):
        caminho_completo = os.path.join(pasta_origem, arquivo)

        # Pular diretorios
        if os.path.isdir(caminho_completo):
            continue

        # Encontrar categoria
        extensao = Path(arquivo).suffix.lower()
        categoria_encontrada = None

        for categoria, extensoes in CATEGORIAS.items():
            if extensao in extensoes:
                categoria_encontrada = categoria
                break

        if categoria_encontrada is None:
            categoria_encontrada = "Outros"
            arquivos_nao_classificados.append(arquivo)

        # Criar pasta da categoria
        pasta_categoria = os.path.join(pasta_destino, categoria_encontrada)
        os.makedirs(pasta_categoria, exist_ok=True)

        # Mover arquivo
        destino = os.path.join(pasta_categoria, arquivo)
        shutil.copy2(caminho_completo, destino)
        print(f"  [{categoria_encontrada}] {arquivo}")
        arquivos_movidos += 1

    print(f"\nTotal de arquivos organizados: {arquivos_movidos}")
    if arquivos_nao_classificados:
        print(f"Nao classificados: {', '.join(arquivos_nao_classificados)}")

    return pasta_destino


def listar_organizacao(pasta):
    """Lista a estrutura organizada."""
    print("\n=== Estrutura Organizada ===\n")

    for categoria in sorted(os.listdir(pasta)):
        caminho_categoria = os.path.join(pasta, categoria)
        if os.path.isdir(caminho_categoria):
            arquivos = os.listdir(caminho_categoria)
            print(f"  {categoria}/ ({len(arquivos)} arquivos)")
            for arq in sorted(arquivos):
                tamanho = os.path.getsize(os.path.join(caminho_categoria, arq))
                print(f"    - {arq} ({tamanho} bytes)")


def organizar_por_data(pasta_origem):
    """Organiza arquivos por data de modificacao."""
    print("\n=== Organizar por Data ===\n")

    pasta_destino = "pasta_por_data"
    os.makedirs(pasta_destino, exist_ok=True)

    for arquivo in os.listdir(pasta_origem):
        caminho = os.path.join(pasta_origem, arquivo)

        if os.path.isdir(caminho):
            continue

        # Obter data de modificacao
        timestamp = os.path.getmtime(caminho)
        data = datetime.fromtimestamp(timestamp)
        nome_pasta = data.strftime("%Y-%m")

        # Criar pasta por mes
        pasta_mes = os.path.join(pasta_destino, nome_pasta)
        os.makedirs(pasta_mes, exist_ok=True)

        # Copiar arquivo
        shutil.copy2(caminho, os.path.join(pasta_mes, arquivo))
        print(f"  [{nome_pasta}] {arquivo}")

    print("\nArquivos organizados por mes!")


def gerar_relatorio(pasta):
    """Gera relatorio da organizacao."""
    print("\n=== Relatorio de Organizacao ===\n")

    total_arquivos = 0
    total_tamanho = 0
    relatorio = {}

    for root, dirs, files in os.walk(pasta):
        for arquivo in files:
            caminho = os.path.join(root, arquivo)
            tamanho = os.path.getsize(caminho)
            categoria = os.path.relpath(root, pasta).split(os.sep)[0]

            if categoria not in relatorio:
                relatorio[categoria] = {"quantidade": 0, "tamanho": 0}

            relatorio[categoria]["quantidade"] += 1
            relatorio[categoria]["tamanho"] += tamanho
            total_arquivos += 1
            total_tamanho += tamanho

    # Exibir relatorio
    print(f"{'Categoria':<20} {'Arquivos':<10} {'Tamanho'}")
    print("-" * 45)

    for cat, dados in sorted(relatorio.items()):
        print(
            f"  {cat:<18} {dados['quantidade']:<10} "
            f"{dados['tamanho']:,} bytes"
        )

    print("-" * 45)
    print(f"  {'TOTAL':<18} {total_arquivos:<10} {total_tamanho:,} bytes")


def limpar_demonstracao():
    """Remove pastas criadas na demonstracao."""
    pastas = ["pasta_bagunca", "pasta_organizada", "pasta_por_data"]
    for pasta in pastas:
        if os.path.exists(pasta):
            shutil.rmtree(pasta)
    print("\nPastas de demonstracao removidas.")


def main():
    """Executa todas as demonstracoes."""
    print("=" * 60)
    print("  EXEMPLO 05 - Organizacao Automatica de Arquivos")
    print("=" * 60)
    print()

    # Criar arquivos de teste
    pasta_teste = criar_arquivos_teste()

    # Organizar por tipo
    pasta_organizada = organizar_por_tipo(pasta_teste)

    # Listar organizacao
    listar_organizacao(pasta_organizada)

    # Organizar por data
    organizar_por_data(pasta_teste)

    # Gerar relatorio
    gerar_relatorio(pasta_organizada)

    # Limpar
    print("\nDeseja limpar os arquivos de demonstracao?")
    resposta = input("Limpar? (s/n): ").strip().lower()
    if resposta == "s":
        limpar_demonstracao()
    else:
        print("Arquivos mantidos para inspecao.")

    print("\n" + "=" * 60)
    print("  Exemplo concluido!")
    print("=" * 60)


if __name__ == "__main__":
    main()
