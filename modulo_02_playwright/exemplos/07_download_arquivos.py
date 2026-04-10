"""
Modulo 02 - Exemplo 07: Download Automatico de Arquivos
========================================================
Aprenda a baixar arquivos automaticamente de paginas web,
incluindo PDFs, imagens e outros tipos de arquivo.

Execute: python modulo_02_playwright/exemplos/07_download_arquivos.py
"""

import os

from playwright.sync_api import sync_playwright


def download_basico():
    """Demonstra download basico de arquivo."""
    print("=== Download Basico ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.set_content("""
        <html>
        <body>
            <h1>Pagina de Downloads</h1>
            <a href="data:text/plain;charset=utf-8,Conteudo do arquivo de teste"
               download="arquivo_teste.txt">
                Baixar Arquivo de Texto
            </a>
        </body>
        </html>
        """)

        # Configurar para capturar o download
        with page.expect_download() as download_info:
            page.click("a")

        download = download_info.value

        # Salvar o arquivo
        caminho_destino = "downloads/arquivo_teste.txt"
        os.makedirs("downloads", exist_ok=True)
        download.save_as(caminho_destino)

        print(f"Arquivo baixado: {download.suggested_filename}")
        print(f"Salvo em: {caminho_destino}")

        # Ler conteudo do arquivo baixado
        with open(caminho_destino, "r") as f:
            conteudo = f.read()
        print(f"Conteudo: {conteudo}")

        browser.close()


def download_multiplos():
    """Demonstra download de multiplos arquivos."""
    print("\n=== Download de Multiplos Arquivos ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.set_content("""
        <html>
        <body>
            <h1>Multiplos Downloads</h1>
            <ul>
                <li>
                    <a href="data:text/csv;charset=utf-8,nome,idade%0AAna,25%0ABruno,30"
                       download="dados1.csv" class="download-link">
                        Dados CSV 1
                    </a>
                </li>
                <li>
                    <a href="data:text/csv;charset=utf-8,produto,preco%0ANotebook,3500"
                       download="dados2.csv" class="download-link">
                        Dados CSV 2
                    </a>
                </li>
                <li>
                    <a href="data:application/json;charset=utf-8,%7B%22ok%22%7D"
                       download="config.json" class="download-link">
                        Configuracao JSON
                    </a>
                </li>
            </ul>
        </body>
        </html>
        """)

        os.makedirs("downloads", exist_ok=True)

        # Encontrar todos os links de download
        links = page.query_selector_all(".download-link")
        print(f"Encontrados {len(links)} arquivos para download")

        for i, link in enumerate(links, 1):
            texto = link.inner_text()
            print(f"\n  Baixando {i}/{len(links)}: {texto}...")

            with page.expect_download() as download_info:
                link.click()

            download = download_info.value
            nome_arquivo = download.suggested_filename
            caminho = f"downloads/{nome_arquivo}"
            download.save_as(caminho)
            print(f"  Salvo: {caminho}")

            # Mostrar tamanho do arquivo
            tamanho = os.path.getsize(caminho)
            print(f"  Tamanho: {tamanho} bytes")

        # Listar arquivos baixados
        print("\nArquivos na pasta downloads/:")
        for arquivo in os.listdir("downloads"):
            print(f"  - {arquivo}")

        browser.close()


def download_com_espera():
    """Demonstra download com espera e tratamento de erros."""
    print("\n=== Download com Espera e Tratamento de Erros ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.set_content("""
        <html>
        <body>
            <h1>Download com Processamento</h1>
            <button id="btnGerar">Gerar Relatorio</button>
            <div id="status">Clique para gerar o relatorio</div>
            <a id="linkDownload" style="display:none"
               href="data:text/plain;charset=utf-8,Relatorio gerado com sucesso!"
               download="relatorio.txt">
                Baixar Relatorio
            </a>
            <script>
                document.getElementById('btnGerar').addEventListener('click', () => {
                    var st = document.getElementById('status');
                    st.textContent = 'Gerando relatorio...';
                    setTimeout(() => {
                        st.textContent = 'Relatorio pronto!';
                        var dl = document.getElementById('linkDownload');
                        dl.style.display = 'block';
                    }, 2000);
                });
            </script>
        </body>
        </html>
        """)

        # Clicar para gerar o relatorio
        print("Clicando em 'Gerar Relatorio'...")
        page.click("#btnGerar")

        # Esperar o link de download aparecer
        print("Esperando relatorio ser gerado...")
        page.wait_for_selector("#linkDownload", state="visible", timeout=10000)

        status = page.inner_text("#status")
        print(f"Status: {status}")

        # Fazer o download
        os.makedirs("downloads", exist_ok=True)
        with page.expect_download() as download_info:
            page.click("#linkDownload")

        download = download_info.value
        caminho = f"downloads/{download.suggested_filename}"
        download.save_as(caminho)
        print(f"Relatorio salvo em: {caminho}")

        browser.close()


if __name__ == "__main__":
    print("=" * 60)
    print("  EXEMPLO 07 - Download Automatico de Arquivos")
    print("=" * 60)

    download_basico()
    download_multiplos()
    download_com_espera()

    print("\n" + "=" * 60)
    print("  Exemplo concluido!")
    print("=" * 60)
