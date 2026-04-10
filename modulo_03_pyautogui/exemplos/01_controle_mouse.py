"""
Modulo 03 - Exemplo 01: Controle do Mouse com PyAutoGUI
========================================================
Aprenda a controlar o mouse: mover, clicar, arrastar e scroll.

Execute: python modulo_03_pyautogui/exemplos/01_controle_mouse.py
"""

import time

import pyautogui


def informacoes_tela():
    """Exibe informacoes sobre a tela e o mouse."""
    print("=== Informacoes da Tela ===\n")

    largura, altura = pyautogui.size()
    print(f"Resolucao: {largura}x{altura}")

    x, y = pyautogui.position()
    print(f"Posicao atual do mouse: ({x}, {y})")

    # Verificar se uma coordenada esta na tela
    print(f"(100, 100) esta na tela? {pyautogui.onScreen(100, 100)}")
    print(f"(99999, 99999) esta na tela? {pyautogui.onScreen(99999, 99999)}")
    print()


def movimentos_basicos():
    """Demonstra movimentos basicos do mouse."""
    print("=== Movimentos Basicos ===\n")

    largura, altura = pyautogui.size()
    centro_x = largura // 2
    centro_y = altura // 2

    # Movimento absoluto (moveTo)
    print("1. Movendo para o centro da tela...")
    pyautogui.moveTo(centro_x, centro_y, duration=1)

    pos = pyautogui.position()
    print(f"   Posicao: ({pos[0]}, {pos[1]})")

    # Movimento relativo (moveRel)
    print("\n2. Movendo 100px para a direita...")
    pyautogui.moveRel(100, 0, duration=0.5)

    print("3. Movendo 100px para baixo...")
    pyautogui.moveRel(0, 100, duration=0.5)

    print("4. Movendo 100px para a esquerda...")
    pyautogui.moveRel(-100, 0, duration=0.5)

    print("5. Movendo 100px para cima...")
    pyautogui.moveRel(0, -100, duration=0.5)

    pos = pyautogui.position()
    print(f"\n   Posicao final: ({pos[0]}, {pos[1]})")
    print()


def tipos_de_clique():
    """Demonstra diferentes tipos de clique."""
    print("=== Tipos de Clique ===\n")

    largura, altura = pyautogui.size()
    centro_x = largura // 2
    centro_y = altura // 2

    # Clique simples
    print("1. Clique simples no centro...")
    pyautogui.click(centro_x, centro_y)
    time.sleep(0.5)

    # Clique duplo
    print("2. Clique duplo...")
    pyautogui.doubleClick(centro_x, centro_y)
    time.sleep(0.5)

    # Clique direito
    print("3. Clique direito...")
    pyautogui.rightClick(centro_x, centro_y)
    time.sleep(0.5)

    # Clique triplo (selecionar paragrafo)
    print("4. Clique triplo...")
    pyautogui.tripleClick(centro_x, centro_y)
    time.sleep(0.5)

    # Clique com botao do meio
    print("5. Clique do meio...")
    pyautogui.middleClick(centro_x, centro_y)

    print("\nExemplos de uso:")
    print("  click() - Selecionar, pressionar botoes")
    print("  doubleClick() - Abrir arquivos, selecionar palavras")
    print("  rightClick() - Abrir menu de contexto")
    print("  tripleClick() - Selecionar linhas/paragrafos")
    print()


def arrastar_mouse():
    """Demonstra como arrastar o mouse."""
    print("=== Arrastar Mouse (Drag) ===\n")

    largura, altura = pyautogui.size()
    centro_x = largura // 2
    centro_y = altura // 2

    # Arrastar de forma absoluta
    print("1. Arrastando de (centro) para (centro + 200, centro + 100)...")
    pyautogui.moveTo(centro_x, centro_y, duration=0.5)
    pyautogui.drag(200, 100, duration=1)

    # Arrastar de volta
    print("2. Arrastando de volta...")
    pyautogui.drag(-200, -100, duration=1)

    # Arrastar para posicao absoluta
    print("3. Arrastando para posicao absoluta...")
    pyautogui.moveTo(centro_x - 100, centro_y, duration=0.5)
    pyautogui.dragTo(centro_x + 100, centro_y, duration=1)

    print("\nExemplos de uso:")
    print("  drag() - Mover arquivos, redimensionar janelas")
    print("  dragTo() - Arrastar para posicao especifica")
    print()


def scroll_mouse():
    """Demonstra o uso do scroll do mouse."""
    print("=== Scroll do Mouse ===\n")

    # Scroll para cima
    print("1. Scroll para cima (5 clicks)...")
    pyautogui.scroll(5)
    time.sleep(0.5)

    # Scroll para baixo
    print("2. Scroll para baixo (5 clicks)...")
    pyautogui.scroll(-5)
    time.sleep(0.5)

    # Scroll em posicao especifica
    largura, altura = pyautogui.size()
    print("3. Scroll no centro da tela...")
    pyautogui.scroll(3, x=largura // 2, y=altura // 2)

    print("\nExemplos de uso:")
    print("  scroll(5) - Rolar para cima")
    print("  scroll(-5) - Rolar para baixo")
    print("  scroll(3, x=100, y=200) - Rolar em posicao especifica")
    print()


def rastrear_mouse():
    """Demonstra como rastrear a posicao do mouse em tempo real."""
    print("=== Rastrear Posicao do Mouse ===\n")
    print("Movimente o mouse por 5 segundos...")
    print("(Posicoes serao capturadas a cada 0.5s)\n")

    posicoes = []
    for i in range(10):
        x, y = pyautogui.position()
        posicoes.append((x, y))
        print(f"  [{i + 1}] Posicao: ({x}, {y})")
        time.sleep(0.5)

    print(f"\n  Total de posicoes capturadas: {len(posicoes)}")
    print(f"  Posicao inicial: {posicoes[0]}")
    print(f"  Posicao final: {posicoes[-1]}")


def main():
    """Executa todas as demonstracoes."""
    print("=" * 60)
    print("  EXEMPLO 01 - Controle do Mouse com PyAutoGUI")
    print("=" * 60)
    print()

    # Configurar seguranca
    pyautogui.FAILSAFE = True
    pyautogui.PAUSE = 0.25

    informacoes_tela()

    print("NOTA: Os proximos exemplos vao mover o mouse na tela.")
    print("Mova o mouse para o canto superior esquerdo para parar.\n")

    resposta = input("Continuar com demonstracoes de mouse? (s/n): ").strip().lower()
    if resposta != "s":
        print("Demonstracao cancelada.")
        return

    movimentos_basicos()
    tipos_de_clique()
    scroll_mouse()
    rastrear_mouse()

    print("\n" + "=" * 60)
    print("  Exemplo concluido!")
    print("=" * 60)


if __name__ == "__main__":
    main()
