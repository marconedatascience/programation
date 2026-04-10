"""
Projeto 01: Web Scraping de Noticias
=====================================
Extrai noticias de portais de tecnologia e salva em
diferentes formatos (JSON, CSV, HTML).

Este projeto demonstra um caso real de web scraping
usando Playwright para automatizar a coleta de noticias.

Execute: python modulo_04_projetos_praticos/projeto_01_web_scraping/scraper_noticias.py
"""

import csv
import json
import os
from datetime import datetime

from playwright.sync_api import sync_playwright

# Diretorio de saida
DIRETORIO_SAIDA = "modulo_04_projetos_praticos/projeto_01_web_scraping/resultados"


def criar_pagina_noticias(page):
    """Cria uma pagina simulada de noticias para demonstracao."""
    page.set_content("""
    <html>
    <head>
        <style>
            body { font-family: Arial; margin: 0; padding: 20px; background: #f5f5f5; }
            .header { background: #1a1a2e; color: white; padding: 20px;
                      margin: -20px -20px 20px; }
            .header h1 { margin: 0; }
            .noticia {
                background: white; padding: 20px; margin: 15px 0;
                border-radius: 8px; box-shadow: 0 2px 5px rgba(0,0,0,0.1);
            }
            .noticia h2 { margin: 0 0 10px; color: #1a1a2e; }
            .noticia h2 a { color: #1a1a2e; text-decoration: none; }
            .noticia h2 a:hover { color: #e94560; }
            .noticia .resumo { color: #666; line-height: 1.6; }
            .noticia .meta {
                color: #999; font-size: 12px; margin-top: 10px;
                display: flex; gap: 15px;
            }
            .noticia .categoria {
                background: #e94560; color: white; padding: 2px 8px;
                border-radius: 4px; font-size: 11px;
            }
        </style>
    </head>
    <body>
        <div class="header">
            <h1>TechNews Brasil</h1>
            <p>As ultimas noticias de tecnologia</p>
        </div>

        <div class="noticia" data-id="1">
            <span class="categoria">Inteligencia Artificial</span>
            <h2><a href="/noticia/1">
                Python 4.0 sera lancado com suporte nativo a IA generativa
            </a></h2>
            <p class="resumo">
                A nova versao do Python promete revolucionar o desenvolvimento
                com integracoes nativas para modelos de linguagem e ferramentas
                de IA generativa.
            </p>
            <div class="meta">
                <span class="autor">Por Carlos Tech</span>
                <span class="data">10/04/2024</span>
                <span class="tempo-leitura">5 min de leitura</span>
            </div>
        </div>

        <div class="noticia" data-id="2">
            <span class="categoria">Automacao</span>
            <h2><a href="/noticia/2">
                Empresas brasileiras economizam 40% com automacao de processos
            </a></h2>
            <p class="resumo">
                Estudo revela que empresas que investiram em automacao com
                Python e ferramentas como Playwright e PyAutoGUI reduziram
                custos operacionais significativamente.
            </p>
            <div class="meta">
                <span class="autor">Por Ana Dados</span>
                <span class="data">09/04/2024</span>
                <span class="tempo-leitura">8 min de leitura</span>
            </div>
        </div>

        <div class="noticia" data-id="3">
            <span class="categoria">Web Development</span>
            <h2><a href="/noticia/3">
                Playwright ultrapassa Selenium como ferramenta mais usada para testes
            </a></h2>
            <p class="resumo">
                Segundo pesquisa da Stack Overflow, o Playwright se tornou a
                ferramenta preferida dos desenvolvedores para automacao de
                testes e web scraping.
            </p>
            <div class="meta">
                <span class="autor">Por Pedro Web</span>
                <span class="data">08/04/2024</span>
                <span class="tempo-leitura">4 min de leitura</span>
            </div>
        </div>

        <div class="noticia" data-id="4">
            <span class="categoria">Data Science</span>
            <h2><a href="/noticia/4">
                Brasil entra no top 10 de paises com mais cientistas de dados
            </a></h2>
            <p class="resumo">
                O crescimento exponencial de cursos online e bootcamps
                impulsionou o Brasil no ranking mundial de profissionais
                de data science.
            </p>
            <div class="meta">
                <span class="autor">Por Maria ML</span>
                <span class="data">07/04/2024</span>
                <span class="tempo-leitura">6 min de leitura</span>
            </div>
        </div>

        <div class="noticia" data-id="5">
            <span class="categoria">Seguranca</span>
            <h2><a href="/noticia/5">
                Nova lei de protecao de dados exige automacao de compliance
            </a></h2>
            <p class="resumo">
                Atualizacao da LGPD torna obrigatorio o uso de ferramentas
                automatizadas para auditoria e compliance de dados pessoais
                em empresas com mais de 100 funcionarios.
            </p>
            <div class="meta">
                <span class="autor">Por Lucas Sec</span>
                <span class="data">06/04/2024</span>
                <span class="tempo-leitura">7 min de leitura</span>
            </div>
        </div>
    </body>
    </html>
    """)


def extrair_noticias(page):
    """Extrai noticias da pagina."""
    noticias = []
    elementos = page.query_selector_all(".noticia")

    for elemento in elementos:
        noticia_id = elemento.get_attribute("data-id")
        categoria = elemento.query_selector(".categoria").inner_text()
        titulo_el = elemento.query_selector("h2 a")
        titulo = titulo_el.inner_text().strip()
        link = titulo_el.get_attribute("href")
        resumo = elemento.query_selector(".resumo").inner_text().strip()
        autor = elemento.query_selector(".autor").inner_text()
        data = elemento.query_selector(".data").inner_text()
        tempo_leitura = elemento.query_selector(".tempo-leitura").inner_text()

        noticias.append({
            "id": noticia_id,
            "categoria": categoria,
            "titulo": titulo,
            "link": link,
            "resumo": resumo,
            "autor": autor,
            "data_publicacao": data,
            "tempo_leitura": tempo_leitura,
            "data_coleta": datetime.now().isoformat(),
        })

    return noticias


def salvar_json(noticias, caminho):
    """Salva noticias em formato JSON."""
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(noticias, f, ensure_ascii=False, indent=2)
    print(f"  JSON salvo: {caminho}")


def salvar_csv(noticias, caminho):
    """Salva noticias em formato CSV."""
    if not noticias:
        return

    campos = noticias[0].keys()
    with open(caminho, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=campos)
        writer.writeheader()
        writer.writerows(noticias)
    print(f"  CSV salvo: {caminho}")


def gerar_relatorio_html(noticias, caminho):
    """Gera relatorio HTML com as noticias."""
    data_atual = datetime.now().strftime("%d/%m/%Y %H:%M")

    cards_html = ""
    for n in noticias:
        cards_html += f"""
        <div class="card">
            <span class="badge">{n['categoria']}</span>
            <h3>{n['titulo']}</h3>
            <p>{n['resumo']}</p>
            <div class="info">
                <span>{n['autor']}</span>
                <span>{n['data_publicacao']}</span>
                <span>{n['tempo_leitura']}</span>
            </div>
        </div>
        """

    html = f"""
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
        <meta charset="UTF-8">
        <title>Relatorio de Noticias</title>
        <style>
            body {{ font-family: Arial; max-width: 800px; margin: 0 auto;
                   padding: 20px; background: #f0f2f5; }}
            h1 {{ color: #1a1a2e; border-bottom: 3px solid #e94560;
                 padding-bottom: 10px; }}
            .meta-info {{ color: #666; margin-bottom: 20px; }}
            .card {{ background: white; padding: 20px; margin: 15px 0;
                    border-radius: 8px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }}
            .card h3 {{ color: #1a1a2e; margin: 10px 0; }}
            .card p {{ color: #555; line-height: 1.6; }}
            .badge {{ background: #e94560; color: white; padding: 3px 10px;
                     border-radius: 12px; font-size: 12px; }}
            .info {{ color: #999; font-size: 12px; display: flex; gap: 15px;
                    margin-top: 10px; }}
            .footer {{ text-align: center; color: #999; margin-top: 30px;
                      font-size: 12px; }}
        </style>
    </head>
    <body>
        <h1>Relatorio de Noticias de Tecnologia</h1>
        <p class="meta-info">
            Data da coleta: {data_atual} |
            Total de noticias: {len(noticias)}
        </p>
        {cards_html}
        <p class="footer">
            Relatorio gerado automaticamente com Playwright |
            Curso de Automacao
        </p>
    </body>
    </html>
    """

    with open(caminho, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"  HTML salvo: {caminho}")


def main():
    """Executa o scraper de noticias."""
    print("=" * 60)
    print("  PROJETO 01 - Web Scraping de Noticias")
    print("=" * 60)
    print()

    # Criar diretorio de saida
    os.makedirs(DIRETORIO_SAIDA, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Carregar pagina de noticias (simulada)
        print("[1/4] Carregando pagina de noticias...")
        criar_pagina_noticias(page)
        print("  Pagina carregada com sucesso!")

        # Extrair noticias
        print("\n[2/4] Extraindo noticias...")
        noticias = extrair_noticias(page)
        print(f"  Encontradas {len(noticias)} noticias")

        # Mostrar resumo
        print("\n  Noticias encontradas:")
        for i, n in enumerate(noticias, 1):
            print(f"    {i}. [{n['categoria']}] {n['titulo'][:50]}...")

        # Salvar dados
        print("\n[3/4] Salvando dados...")
        salvar_json(noticias, os.path.join(DIRETORIO_SAIDA, "noticias.json"))
        salvar_csv(noticias, os.path.join(DIRETORIO_SAIDA, "noticias.csv"))

        # Gerar relatorio HTML
        print("\n[4/4] Gerando relatorio HTML...")
        gerar_relatorio_html(
            noticias, os.path.join(DIRETORIO_SAIDA, "relatorio_noticias.html")
        )

        # Capturar screenshot
        page.screenshot(
            path=os.path.join(DIRETORIO_SAIDA, "screenshot_noticias.png"),
            full_page=True,
        )
        print("  Screenshot salva!")

        browser.close()

    # Resumo final
    print("\n" + "=" * 60)
    print("  RESUMO")
    print("=" * 60)
    print(f"  Noticias coletadas: {len(noticias)}")
    print("  Arquivos gerados:")
    for arquivo in os.listdir(DIRETORIO_SAIDA):
        tamanho = os.path.getsize(os.path.join(DIRETORIO_SAIDA, arquivo))
        print(f"    - {arquivo} ({tamanho:,} bytes)")
    print("=" * 60)


if __name__ == "__main__":
    main()
