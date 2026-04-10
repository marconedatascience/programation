"""
Modulo 01 - Verificacao de Instalacao
=====================================
Este script verifica se todas as dependencias do curso estao instaladas
corretamente no seu ambiente.

Execute: python modulo_01_introducao/verificar_instalacao.py
"""

import sys


def verificar_python():
    """Verifica a versao do Python."""
    versao = sys.version_info
    if versao.major >= 3 and versao.minor >= 10:
        print(f"[OK] Python {versao.major}.{versao.minor}.{versao.micro}")
        return True
    else:
        print(
            f"[ERRO] Python {versao.major}.{versao.minor}.{versao.micro} "
            "- Necessario Python 3.10+"
        )
        return False


def verificar_pacote(nome_pacote, nome_import=None):
    """Verifica se um pacote esta instalado."""
    if nome_import is None:
        nome_import = nome_pacote
    try:
        modulo = __import__(nome_import)
        versao = getattr(modulo, "__version__", "versao desconhecida")
        print(f"[OK] {nome_pacote} ({versao})")
        return True
    except ImportError:
        print(f"[ERRO] {nome_pacote} nao esta instalado")
        return False


def verificar_playwright():
    """Verifica se o Playwright e seus navegadores estao instalados."""
    try:
        from playwright.sync_api import sync_playwright

        print("[OK] Playwright importado com sucesso")

        with sync_playwright() as p:
            try:
                browser = p.chromium.launch(headless=True)
                browser.close()
                print("[OK] Navegador Chromium disponivel")
            except Exception as e:
                print(f"[AVISO] Chromium nao disponivel: {e}")
                print("    Execute: playwright install chromium")

        return True
    except ImportError:
        print("[ERRO] Playwright nao esta instalado")
        return False
    except Exception as e:
        print(f"[AVISO] Playwright instalado, mas houve um problema: {e}")
        return True


def main():
    """Executa todas as verificacoes."""
    print("=" * 60)
    print("  VERIFICACAO DE INSTALACAO - Curso de Automacao")
    print("=" * 60)
    print()

    resultados = []

    # Verificar Python
    print("--- Python ---")
    resultados.append(verificar_python())
    print()

    # Verificar pacotes principais
    print("--- Pacotes Principais ---")
    resultados.append(verificar_pacote("playwright"))
    resultados.append(verificar_pacote("pyautogui"))
    print()

    # Verificar pacotes auxiliares
    print("--- Pacotes Auxiliares ---")
    resultados.append(verificar_pacote("PIL", "PIL"))
    resultados.append(verificar_pacote("openpyxl"))
    resultados.append(verificar_pacote("beautifulsoup4", "bs4"))
    resultados.append(verificar_pacote("requests"))
    resultados.append(verificar_pacote("dotenv", "dotenv"))
    resultados.append(verificar_pacote("schedule"))
    print()

    # Verificar Playwright navegadores
    print("--- Navegadores Playwright ---")
    resultados.append(verificar_playwright())
    print()

    # Resultado final
    print("=" * 60)
    if all(resultados):
        print("  TUDO PRONTO! Voce pode comecar o curso!")
    else:
        print("  ATENCAO: Alguns itens precisam ser corrigidos.")
        print("  Execute: pip install -r requirements.txt")
        print("  E depois: playwright install")
    print("=" * 60)


if __name__ == "__main__":
    main()
