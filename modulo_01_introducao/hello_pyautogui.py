"""
Modulo 01 - Hello PyAutoGUI!
=============================
Seu primeiro script de automacao desktop com PyAutoGUI.
Este exemplo demonstra as funcoes basicas do PyAutoGUI.

Execute: python modulo_01_introducao/hello_pyautogui.py
"""


import pyautogui


def demonstrar_informacoes_tela():
    """Mostra informacoes sobre a tela."""
    print("=== Informacoes da Tela ===")

    # Tamanho da tela
    largura, altura = pyautogui.size()
    print(f"Resolucao da tela: {largura}x{altura}")

    # Posicao atual do mouse
    x, y = pyautogui.position()
    print(f"Posicao atual do mouse: ({x}, {y})")
    print()


def demonstrar_movimento_mouse():
    """Demonstra movimentos do mouse."""
    print("=== Movimento do Mouse ===")

    # Salva posicao original
    pos_original = pyautogui.position()

    # Move o mouse para o centro da tela
    largura, altura = pyautogui.size()
    centro_x, centro_y = largura // 2, altura // 2

    print(f"Movendo mouse para o centro ({centro_x}, {centro_y})...")
    pyautogui.moveTo(centro_x, centro_y, duration=1)

    # Move o mouse em um quadrado
    print("Desenhando um quadrado com o mouse...")
    deslocamento = 100
    pyautogui.moveRel(deslocamento, 0, duration=0.5)
    pyautogui.moveRel(0, deslocamento, duration=0.5)
    pyautogui.moveRel(-deslocamento, 0, duration=0.5)
    pyautogui.moveRel(0, -deslocamento, duration=0.5)

    # Volta para a posicao original
    pyautogui.moveTo(pos_original[0], pos_original[1], duration=0.5)
    print("Mouse voltou para a posicao original!")
    print()


def demonstrar_teclado():
    """Demonstra funcoes do teclado."""
    print("=== Funcoes do Teclado ===")

    # Mostra como digitar texto
    print("Funcao typewrite() - digita texto caractere por caractere")
    print("Funcao hotkey() - pressiona combinacoes de teclas")
    print("Funcao press() - pressiona uma tecla especifica")
    print()

    # Exemplo de como seria usado (sem executar para nao interferir)
    print("Exemplos de uso:")
    print("  pyautogui.typewrite('Hello World', interval=0.1)")
    print("  pyautogui.hotkey('ctrl', 'c')  # Copiar")
    print("  pyautogui.hotkey('ctrl', 'v')  # Colar")
    print("  pyautogui.press('enter')        # Pressionar Enter")
    print()


def demonstrar_screenshot():
    """Demonstra captura de tela."""
    print("=== Captura de Tela ===")

    # Captura a tela inteira
    print("Capturando tela inteira...")
    screenshot = pyautogui.screenshot()
    screenshot.save("screenshot_desktop.png")
    print("Screenshot salva como 'screenshot_desktop.png'")

    # Captura uma regiao especifica
    print("Capturando regiao especifica (200x200 no canto superior esquerdo)...")
    regiao = pyautogui.screenshot(region=(0, 0, 200, 200))
    regiao.save("screenshot_regiao.png")
    print("Screenshot da regiao salva como 'screenshot_regiao.png'")
    print()


def demonstrar_seguranca():
    """Demonstra os recursos de seguranca do PyAutoGUI."""
    print("=== Recursos de Seguranca ===")

    # FAILSAFE - mover o mouse para o canto superior esquerdo para parar
    print(f"FAILSAFE ativo: {pyautogui.FAILSAFE}")
    print("  -> Mova o mouse para o canto superior esquerdo para parar o script!")

    # Pausa entre acoes
    pyautogui.PAUSE = 0.5
    print(f"PAUSE entre acoes: {pyautogui.PAUSE} segundos")
    print("  -> Adiciona um delay automatico entre cada acao do PyAutoGUI")
    print()


def main():
    """Executa todas as demonstracoes."""
    print("=" * 60)
    print("  HELLO PYAUTOGUI! - Primeiro Exemplo")
    print("=" * 60)
    print()

    demonstrar_informacoes_tela()
    demonstrar_seguranca()
    demonstrar_teclado()

    # Perguntar antes de mover o mouse
    print("NOTA: As demonstracoes de mouse e screenshot vao mover o mouse")
    print("e capturar a tela. Deseja continuar?")
    print()

    resposta = input("Continuar? (s/n): ").strip().lower()
    if resposta == "s":
        demonstrar_movimento_mouse()
        demonstrar_screenshot()
    else:
        print("Demonstracao de mouse/screenshot pulada.")

    print()
    print("=" * 60)
    print("  Primeiro exemplo concluido!")
    print("  Proximo: Modulo 02 - Playwright em detalhe")
    print("=" * 60)


if __name__ == "__main__":
    main()
