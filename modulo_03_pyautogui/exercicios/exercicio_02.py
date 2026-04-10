"""
Modulo 03 - Exercicio 02: Organizar Arquivos por Tipo
======================================================
Objetivo: Criar um organizador de arquivos que separa
arquivos por tipo em pastas automaticamente.

Execute: python modulo_03_pyautogui/exercicios/exercicio_02.py
"""

import os
import shutil
from datetime import datetime
from pathlib import Path

# Categorias de arquivos
CATEGORIAS = {
    "Imagens": {
        "extensoes": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
        "icone": "[IMG]",
    },
    "Documentos": {
        "extensoes": [".pdf", ".doc", ".docx", ".txt", ".odt", ".rtf"],
        "icone": "[DOC]",
    },
    "Planilhas": {
        "extensoes": [".xls", ".xlsx", ".csv", ".ods"],
        "icone": "[XLS]",
    },
    "Videos": {
        "extensoes": [".mp4", ".avi", ".mkv", ".mov", ".wmv"],
        "icone": "[VID]",
    },
    "Audio": {
        "extensoes": [".mp3", ".wav", ".flac", ".aac", ".ogg"],
        "icone": "[AUD]",
    },
    "Codigo": {
        "extensoes": [".py", ".js", ".html", ".css", ".java", ".cpp", ".ts"],
        "icone": "[COD]",
    },
    "Compactados": {
        "extensoes": [".zip", ".rar", ".7z", ".tar", ".gz"],
        "icone": "[ZIP]",
    },
}


def obter_categoria(extensao):
    """Retorna a categoria de um arquivo pela extensao."""
    extensao = extensao.lower()
    for categoria, info in CATEGORIAS.items():
        if extensao in info["extensoes"]:
            return categoria, info["icone"]
    return "Outros", "[???]"


def criar_arquivos_exemplo(pasta):
    """Cria arquivos de exemplo para testar o organizador."""
    print("Criando arquivos de exemplo...\n")

    os.makedirs(pasta, exist_ok=True)

    arquivos = [
        "foto_viagem.jpg", "selfie.png", "wallpaper.bmp",
        "relatorio.pdf", "curriculo.docx", "notas.txt",
        "gastos.xlsx", "dados.csv",
        "tutorial.mp4", "aula.avi",
        "musica.mp3", "podcast.wav",
        "app.py", "site.html", "estilo.css", "script.js",
        "backup.zip", "projeto.tar.gz",
        "readme.md", "config.ini", "dados.xml",
    ]

    for arquivo in arquivos:
        caminho = os.path.join(pasta, arquivo)
        with open(caminho, "w") as f:
            f.write(f"Conteudo de exemplo: {arquivo}")

    print(f"  Criados {len(arquivos)} arquivos em '{pasta}/'")
    return len(arquivos)


def organizar_arquivos(pasta_origem, pasta_destino=None):
    """Organiza arquivos da pasta de origem por categoria."""
    print(f"\nOrganizando arquivos de '{pasta_origem}'...\n")

    if pasta_destino is None:
        pasta_destino = pasta_origem + "_organizado"

    os.makedirs(pasta_destino, exist_ok=True)

    # Estatisticas
    estatisticas = {}
    total_movidos = 0
    erros = 0

    # Processar cada arquivo
    for arquivo in sorted(os.listdir(pasta_origem)):
        caminho_origem = os.path.join(pasta_origem, arquivo)

        # Pular diretorios
        if os.path.isdir(caminho_origem):
            continue

        # Obter categoria
        extensao = Path(arquivo).suffix
        categoria, icone = obter_categoria(extensao)

        # Criar pasta da categoria
        pasta_categoria = os.path.join(pasta_destino, categoria)
        os.makedirs(pasta_categoria, exist_ok=True)

        # Copiar arquivo
        try:
            caminho_destino_arquivo = os.path.join(pasta_categoria, arquivo)
            shutil.copy2(caminho_origem, caminho_destino_arquivo)
            print(f"  {icone} {arquivo} -> {categoria}/")
            total_movidos += 1

            # Atualizar estatisticas
            if categoria not in estatisticas:
                estatisticas[categoria] = 0
            estatisticas[categoria] += 1

        except Exception as e:
            print(f"  [ERRO] {arquivo}: {e}")
            erros += 1

    return estatisticas, total_movidos, erros


def gerar_relatorio(estatisticas, total, erros, pasta_destino):
    """Gera relatorio da organizacao."""
    print("\n" + "=" * 50)
    print("  RELATORIO DE ORGANIZACAO")
    print("=" * 50)

    print(f"\n  Pasta destino: {pasta_destino}")
    print(f"  Data: {datetime.now().strftime('%d/%m/%Y %H:%M')}")
    print()

    print(f"  {'Categoria':<20} {'Arquivos':>10}")
    print("  " + "-" * 32)

    for categoria, qtd in sorted(
        estatisticas.items(), key=lambda x: x[1], reverse=True
    ):
        barra = "#" * qtd
        print(f"  {categoria:<20} {qtd:>10}  {barra}")

    print("  " + "-" * 32)
    print(f"  {'TOTAL':<20} {total:>10}")

    if erros > 0:
        print(f"\n  Erros encontrados: {erros}")

    print()

    # Salvar relatorio em arquivo
    relatorio_path = os.path.join(pasta_destino, "_relatorio.txt")
    with open(relatorio_path, "w", encoding="utf-8") as f:
        f.write("Relatorio de Organizacao\n")
        f.write(f"Data: {datetime.now().strftime('%d/%m/%Y %H:%M')}\n\n")
        for cat, qtd in sorted(estatisticas.items()):
            f.write(f"{cat}: {qtd} arquivos\n")
        f.write(f"\nTotal: {total} arquivos\n")

    print(f"  Relatorio salvo: {relatorio_path}")


def limpar_demonstracao(pastas):
    """Remove pastas de demonstracao."""
    for pasta in pastas:
        if os.path.exists(pasta):
            shutil.rmtree(pasta)
    print("Pastas de demonstracao removidas.")


def main():
    """Executa o organizador de arquivos."""
    print("=" * 60)
    print("  EXERCICIO 02 - Organizador de Arquivos por Tipo")
    print("=" * 60)
    print()

    pasta_origem = "exercicio_pasta_bagunca"
    pasta_destino = "exercicio_pasta_organizada"

    # Criar arquivos de exemplo
    criar_arquivos_exemplo(pasta_origem)

    # Organizar
    estatisticas, total_movidos, erros = organizar_arquivos(
        pasta_origem, pasta_destino
    )

    # Relatorio
    gerar_relatorio(estatisticas, total_movidos, erros, pasta_destino)

    # Mostrar estrutura final
    print("\n  Estrutura final:")
    for categoria in sorted(os.listdir(pasta_destino)):
        caminho = os.path.join(pasta_destino, categoria)
        if os.path.isdir(caminho):
            arquivos = os.listdir(caminho)
            print(f"    {categoria}/ ({len(arquivos)} arquivos)")
            for arq in sorted(arquivos)[:3]:
                print(f"      - {arq}")
            if len(arquivos) > 3:
                print(f"      ... e mais {len(arquivos) - 3}")

    # Limpar
    print()
    resposta = input("Limpar arquivos de demonstracao? (s/n): ").strip().lower()
    if resposta == "s":
        limpar_demonstracao([pasta_origem, pasta_destino])

    print("\n" + "=" * 60)
    print("  Exercicio concluido!")
    print("=" * 60)


if __name__ == "__main__":
    main()
