"""
Modulo 03 - Exercicio 01: Automatizar Abertura de Aplicativos
===============================================================
Objetivo: Criar um script que abre varios aplicativos/sites
automaticamente na sequencia.

Execute: python modulo_03_pyautogui/exercicios/exercicio_01.py
"""

import subprocess
import sys
import time
import webbrowser


def abrir_sites_favoritos():
    """Abre uma lista de sites favoritos no navegador."""
    print("=== Abrir Sites Favoritos ===\n")

    sites = [
        {"nome": "Google", "url": "https://www.google.com"},
        {"nome": "GitHub", "url": "https://github.com"},
        {"nome": "Python.org", "url": "https://www.python.org"},
        {"nome": "Stack Overflow", "url": "https://stackoverflow.com"},
        {"nome": "YouTube", "url": "https://www.youtube.com"},
    ]

    print("Sites que serao abertos:")
    for i, site in enumerate(sites, 1):
        print(f"  {i}. {site['nome']} ({site['url']})")

    print("\nAbrindo sites...")
    for site in sites:
        print(f"  Abrindo {site['nome']}...")
        webbrowser.open(site["url"])
        time.sleep(1)  # Esperar entre cada abertura

    print(f"\n{len(sites)} sites abertos no navegador!")


def abrir_ambiente_desenvolvimento():
    """Simula abertura de um ambiente de desenvolvimento."""
    print("\n=== Ambiente de Desenvolvimento ===\n")

    print("Em um cenario real, este script abriria:\n")

    ferramentas = [
        {
            "nome": "VS Code",
            "comando_linux": "code .",
            "comando_windows": "code .",
            "descricao": "Editor de codigo",
        },
        {
            "nome": "Terminal",
            "comando_linux": "gnome-terminal",
            "comando_windows": "wt",
            "descricao": "Terminal do sistema",
        },
        {
            "nome": "Navegador - Localhost",
            "comando_linux": "xdg-open http://localhost:3000",
            "comando_windows": "start http://localhost:3000",
            "descricao": "Servidor de desenvolvimento",
        },
        {
            "nome": "Postman",
            "comando_linux": "postman",
            "comando_windows": "postman",
            "descricao": "Teste de APIs",
        },
    ]

    for i, ferramenta in enumerate(ferramentas, 1):
        sistema = "Linux" if sys.platform == "linux" else "Windows"
        comando = (
            ferramenta["comando_linux"]
            if sys.platform == "linux"
            else ferramenta["comando_windows"]
        )
        print(f"  {i}. {ferramenta['nome']} - {ferramenta['descricao']}")
        print(f"     Comando ({sistema}): {comando}")
        print()


def rotina_matinal():
    """Simula uma rotina matinal automatizada."""
    print("=== Rotina Matinal Automatizada ===\n")

    print("Script de rotina matinal para o dia a dia:\n")

    codigo = '''
import webbrowser
import subprocess
import time
import pyautogui

def rotina_matinal():
    """Executa a rotina matinal automatizada."""

    print("Bom dia! Iniciando rotina matinal...")
    print()

    # 1. Abrir e-mail
    print("[1/5] Abrindo e-mail...")
    webbrowser.open("https://mail.google.com")
    time.sleep(3)

    # 2. Abrir agenda
    print("[2/5] Abrindo agenda...")
    webbrowser.open("https://calendar.google.com")
    time.sleep(2)

    # 3. Abrir Slack/Teams
    print("[3/5] Abrindo comunicacao...")
    webbrowser.open("https://app.slack.com")
    time.sleep(2)

    # 4. Abrir dashboard de projetos
    print("[4/5] Abrindo dashboard...")
    webbrowser.open("https://github.com")
    time.sleep(2)

    # 5. Abrir noticias de tecnologia
    print("[5/5] Abrindo noticias...")
    webbrowser.open("https://news.ycombinator.com")
    time.sleep(2)

    print()
    print("Rotina matinal concluida!")
    print("Tenha um otimo dia de trabalho!")

if __name__ == "__main__":
    rotina_matinal()
'''

    print(codigo)

    print("\nDica: Salve este script e adicione ao iniciar do sistema!")
    print("  - Linux: Adicione ao ~/.bashrc ou crie um .desktop")
    print("  - Windows: Adicione a pasta de inicializacao")
    print("    (Win+R -> shell:startup)")


def abrir_com_subprocess():
    """Demonstra como abrir programas com subprocess."""
    print("\n=== Abrir Programas com subprocess ===\n")

    print("Exemplos de como abrir programas:\n")

    exemplos = [
        ("Abrir arquivo com aplicativo padrao",
         "subprocess.run(['xdg-open', 'arquivo.pdf'])"),
        ("Abrir VS Code", "subprocess.Popen(['code', '.'])"),
        ("Abrir terminal", "subprocess.Popen(['gnome-terminal'])"),
        ("Executar script", "subprocess.run(['python', 'script.py'])"),
        ("Listar arquivos", "subprocess.run(['ls', '-la'])"),
    ]

    for descricao, codigo in exemplos:
        print(f"  # {descricao}")
        print(f"  {codigo}")
        print()

    # Exemplo real - listar arquivos do diretorio atual
    print("Exemplo real - listando diretorio atual:")
    resultado = subprocess.run(
        ["ls", "-la"] if sys.platform != "win32" else ["dir"],
        capture_output=True,
        text=True,
        shell=(sys.platform == "win32"),
    )
    linhas = resultado.stdout.strip().split("\n")[:5]
    for linha in linhas:
        print(f"  {linha}")
    if len(resultado.stdout.strip().split("\n")) > 5:
        print("  ...")


def main():
    """Executa todas as demonstracoes."""
    print("=" * 60)
    print("  EXERCICIO 01 - Automatizar Abertura de Aplicativos")
    print("=" * 60)
    print()

    # Mostrar rotinas
    abrir_ambiente_desenvolvimento()
    rotina_matinal()
    abrir_com_subprocess()

    # Perguntar se quer abrir sites
    print("\nDeseja abrir os sites favoritos no navegador?")
    resposta = input("Abrir? (s/n): ").strip().lower()
    if resposta == "s":
        abrir_sites_favoritos()
    else:
        print("Abertura de sites pulada.")

    print("\n" + "=" * 60)
    print("  Exercicio concluido!")
    print("=" * 60)


if __name__ == "__main__":
    main()
