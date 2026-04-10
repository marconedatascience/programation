"""
Projeto 03: Organizador Automatico de Arquivos no Desktop
==========================================================
Organiza automaticamente arquivos da pasta de Downloads
por tipo, mantendo tudo organizado sem esforco manual.

Pode ser executado uma vez ou configurado para monitorar
continuamente a pasta.

Execute:
  python modulo_04_projetos_praticos/projeto_03_automacao_desktop/organizador_desktop.py
"""

import json
import os
import shutil
from datetime import datetime
from pathlib import Path

# Configuracao
CATEGORIAS = {
    "Imagens": [
        ".jpg", ".jpeg", ".png", ".gif", ".bmp",
        ".svg", ".webp", ".ico", ".tiff",
    ],
    "Documentos": [".pdf", ".doc", ".docx", ".txt", ".odt", ".rtf", ".tex", ".md"],
    "Planilhas": [".xls", ".xlsx", ".csv", ".ods", ".numbers"],
    "Apresentacoes": [".ppt", ".pptx", ".odp", ".key"],
    "Videos": [".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv", ".webm", ".m4v"],
    "Audio": [".mp3", ".wav", ".flac", ".aac", ".ogg", ".wma", ".m4a"],
    "Compactados": [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz"],
    "Codigo": [".py", ".js", ".ts", ".html", ".css", ".java", ".cpp", ".c",
               ".go", ".rs", ".rb", ".php", ".swift", ".kt"],
    "Dados": [".json", ".xml", ".yaml", ".yml", ".sql", ".db", ".sqlite"],
    "Executaveis": [".exe", ".msi", ".deb", ".rpm", ".dmg", ".app", ".AppImage"],
    "Fontes": [".ttf", ".otf", ".woff", ".woff2", ".eot"],
    "Ebooks": [".epub", ".mobi", ".azw3"],
}


class OrganizadorDesktop:
    """Classe principal para organizar arquivos."""

    def __init__(self, pasta_origem, pasta_destino=None):
        """Inicializa o organizador."""
        self.pasta_origem = pasta_origem
        self.pasta_destino = pasta_destino or pasta_origem
        self.log_operacoes = []
        self.estatisticas = {
            "total_processados": 0,
            "total_movidos": 0,
            "total_ignorados": 0,
            "total_erros": 0,
        }

    def obter_categoria(self, extensao):
        """Retorna a categoria de um arquivo pela extensao."""
        extensao = extensao.lower()
        for categoria, extensoes in CATEGORIAS.items():
            if extensao in extensoes:
                return categoria
        return "Outros"

    def processar_arquivo(self, arquivo, caminho_completo):
        """Processa um unico arquivo."""
        extensao = Path(arquivo).suffix
        if not extensao:
            self.estatisticas["total_ignorados"] += 1
            return

        categoria = self.obter_categoria(extensao)

        # Criar pasta da categoria
        pasta_categoria = os.path.join(self.pasta_destino, categoria)
        os.makedirs(pasta_categoria, exist_ok=True)

        # Verificar se arquivo ja existe no destino
        destino = os.path.join(pasta_categoria, arquivo)
        if os.path.exists(destino):
            # Adicionar timestamp ao nome
            nome_base = Path(arquivo).stem
            destino = os.path.join(
                pasta_categoria,
                f"{nome_base}_{datetime.now().strftime('%Y%m%d_%H%M%S')}{extensao}"
            )

        # Mover arquivo
        try:
            shutil.move(caminho_completo, destino)
            self.estatisticas["total_movidos"] += 1
            self.log_operacoes.append({
                "arquivo": arquivo,
                "categoria": categoria,
                "origem": caminho_completo,
                "destino": destino,
                "horario": datetime.now().isoformat(),
                "status": "sucesso",
            })
            return categoria
        except Exception as e:
            self.estatisticas["total_erros"] += 1
            self.log_operacoes.append({
                "arquivo": arquivo,
                "erro": str(e),
                "horario": datetime.now().isoformat(),
                "status": "erro",
            })
            return None

    def organizar(self):
        """Organiza todos os arquivos da pasta de origem."""
        print(f"Organizando arquivos em: {self.pasta_origem}")
        print(f"Destino: {self.pasta_destino}\n")

        # Listar arquivos (somente arquivos, nao pastas)
        arquivos = []
        for item in os.listdir(self.pasta_origem):
            caminho = os.path.join(self.pasta_origem, item)
            if os.path.isfile(caminho):
                arquivos.append(item)

        if not arquivos:
            print("  Nenhum arquivo para organizar.")
            return

        print(f"  Encontrados {len(arquivos)} arquivos\n")

        # Processar cada arquivo
        for arquivo in sorted(arquivos):
            caminho = os.path.join(self.pasta_origem, arquivo)
            self.estatisticas["total_processados"] += 1

            categoria = self.processar_arquivo(arquivo, caminho)
            if categoria:
                print(f"  [{categoria}] {arquivo}")

    def gerar_relatorio(self):
        """Gera relatorio da organizacao."""
        print("\n" + "=" * 50)
        print("  RELATORIO DE ORGANIZACAO")
        print("=" * 50)
        print(f"  Data: {datetime.now().strftime('%d/%m/%Y %H:%M')}")
        print(f"  Processados: {self.estatisticas['total_processados']}")
        print(f"  Movidos: {self.estatisticas['total_movidos']}")
        print(f"  Ignorados: {self.estatisticas['total_ignorados']}")
        print(f"  Erros: {self.estatisticas['total_erros']}")

        # Contar por categoria
        categorias_count = {}
        for op in self.log_operacoes:
            if op["status"] == "sucesso":
                cat = op["categoria"]
                categorias_count[cat] = categorias_count.get(cat, 0) + 1

        if categorias_count:
            print("\n  Por categoria:")
            for cat, qtd in sorted(
                categorias_count.items(), key=lambda x: x[1], reverse=True
            ):
                barra = "#" * qtd
                print(f"    {cat:<18} {qtd:>3}  {barra}")

        print("=" * 50)

    def salvar_log(self, caminho_log=None):
        """Salva log das operacoes em JSON."""
        if caminho_log is None:
            caminho_log = os.path.join(
                self.pasta_destino,
                f"log_organizacao_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            )

        dados_log = {
            "data_execucao": datetime.now().isoformat(),
            "pasta_origem": self.pasta_origem,
            "pasta_destino": self.pasta_destino,
            "estatisticas": self.estatisticas,
            "operacoes": self.log_operacoes,
        }

        with open(caminho_log, "w", encoding="utf-8") as f:
            json.dump(dados_log, f, ensure_ascii=False, indent=2)

        print(f"\n  Log salvo: {caminho_log}")


def criar_arquivos_demonstracao():
    """Cria arquivos de demonstracao para testar o organizador."""
    pasta = "demo_downloads"
    os.makedirs(pasta, exist_ok=True)

    arquivos = [
        "foto_ferias_2024.jpg", "selfie_equipe.png", "logo_empresa.svg",
        "relatorio_q1.pdf", "ata_reuniao.docx", "anotacoes.txt", "curriculo.pdf",
        "gastos_mes.xlsx", "contatos.csv", "orcamento.ods",
        "apresentacao_projeto.pptx",
        "tutorial_python.mp4", "gravacao_reuniao.avi",
        "playlist_trabalho.mp3", "podcast_tech.wav",
        "projeto_backup.zip", "codigo_fonte.tar.gz",
        "app_web.py", "pagina_inicial.html", "estilos.css", "funcoes.js",
        "config_servidor.json", "dados_api.xml",
        "ebook_python.epub",
        "fonte_custom.ttf",
        "installer.exe",
        "arquivo_misterioso.xyz",
    ]

    for arquivo in arquivos:
        caminho = os.path.join(pasta, arquivo)
        with open(caminho, "w") as f:
            f.write(f"Arquivo de demonstracao: {arquivo}")

    print(f"Criados {len(arquivos)} arquivos em '{pasta}/'")
    return pasta


def main():
    """Executa o organizador de desktop."""
    print("=" * 60)
    print("  PROJETO 03 - Organizador Automatico de Arquivos")
    print("=" * 60)
    print()

    # Criar arquivos de demonstracao
    print("[1/4] Preparando demonstracao...")
    pasta_demo = criar_arquivos_demonstracao()
    pasta_destino = "demo_organizado"

    # Criar e executar organizador
    print("\n[2/4] Organizando arquivos...")
    organizador = OrganizadorDesktop(pasta_demo, pasta_destino)
    organizador.organizar()

    # Gerar relatorio
    print("\n[3/4] Gerando relatorio...")
    organizador.gerar_relatorio()

    # Salvar log
    print("\n[4/4] Salvando log...")
    organizador.salvar_log()

    # Mostrar estrutura final
    print("\n  Estrutura final:")
    for categoria in sorted(os.listdir(pasta_destino)):
        caminho = os.path.join(pasta_destino, categoria)
        if os.path.isdir(caminho):
            arquivos = os.listdir(caminho)
            print(f"    {categoria}/ ({len(arquivos)} arquivos)")
            for arq in sorted(arquivos):
                print(f"      - {arq}")

    # Limpar demonstracao
    print()
    resposta = input("Limpar arquivos de demonstracao? (s/n): ").strip().lower()
    if resposta == "s":
        shutil.rmtree(pasta_demo, ignore_errors=True)
        shutil.rmtree(pasta_destino, ignore_errors=True)
        print("  Arquivos de demonstracao removidos.")

    print("\n" + "=" * 60)
    print("  Projeto concluido!")
    print("=" * 60)


if __name__ == "__main__":
    main()
