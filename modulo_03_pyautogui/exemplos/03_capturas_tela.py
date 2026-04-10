"""
Modulo 03 - Exemplo 03: Capturas de Tela com PyAutoGUI
========================================================
Aprenda a capturar screenshots, localizar elementos na tela
por imagem e verificar cores de pixels.

Execute: python modulo_03_pyautogui/exemplos/03_capturas_tela.py
"""

import os

import pyautogui


def screenshot_completa():
    """Captura screenshot da tela inteira."""
    print("=== Screenshot Completa ===\n")

    # Capturar tela inteira
    screenshot = pyautogui.screenshot()
    screenshot.save("captura_tela_inteira.png")
    print("Screenshot salva: captura_tela_inteira.png")
    print(f"Tamanho: {screenshot.size}")
    print(f"Modo de cor: {screenshot.mode}")
    print()


def screenshot_regiao():
    """Captura screenshot de uma regiao especifica."""
    print("=== Screenshot de Regiao ===\n")

    # Definir regioes para capturar
    regioes = [
        {"nome": "canto_superior_esquerdo", "regiao": (0, 0, 400, 300)},
        {"nome": "centro", "regiao": (312, 234, 400, 300)},
        {"nome": "barra_tarefas", "regiao": (0, 718, 1024, 50)},
    ]

    os.makedirs("capturas", exist_ok=True)

    for r in regioes:
        screenshot = pyautogui.screenshot(region=r["regiao"])
        caminho = f"capturas/{r['nome']}.png"
        screenshot.save(caminho)
        print(
            f"Regiao '{r['nome']}' "
            f"({r['regiao'][2]}x{r['regiao'][3]}) "
            f"salva em: {caminho}"
        )

    print()


def verificar_pixel():
    """Demonstra como verificar a cor de um pixel na tela."""
    print("=== Verificar Cor de Pixel ===\n")

    # Obter cor de um pixel
    coordenadas = [(100, 100), (500, 400), (0, 0)]

    for x, y in coordenadas:
        try:
            cor = pyautogui.pixel(x, y)
            print(f"Pixel ({x}, {y}): RGB = {cor}")
            print(f"  Vermelho: {cor[0]}, Verde: {cor[1]}, Azul: {cor[2]}")
        except Exception as e:
            print(f"Pixel ({x}, {y}): Erro - {e}")

    print()

    # Verificar se pixel tem uma cor especifica
    print("Verificando cor especifica:")
    x, y = 100, 100
    try:
        cor_esperada = pyautogui.pixel(x, y)
        resultado = pyautogui.pixelMatchesColor(
            x, y, cor_esperada, tolerance=10
        )
        print(f"  Pixel ({x},{y}) corresponde a {cor_esperada}? {resultado}")
    except Exception as e:
        print(f"  Erro ao verificar: {e}")

    print()


def localizar_na_tela():
    """Demonstra como localizar imagens na tela."""
    print("=== Localizar Imagens na Tela ===\n")

    print("Para localizar elementos na tela, voce precisa de uma")
    print("imagem de referencia (screenshot do elemento).\n")

    print("Funcoes disponiveis:\n")

    funcoes = [
        (
            "locateOnScreen('botao.png')",
            "Encontra a primeira ocorrencia da imagem na tela",
            "Retorna (left, top, width, height) ou None",
        ),
        (
            "locateAllOnScreen('icone.png')",
            "Encontra todas as ocorrencias",
            "Retorna um gerador de (left, top, width, height)",
        ),
        (
            "locateCenterOnScreen('botao.png')",
            "Encontra o centro da imagem",
            "Retorna (x, y) do centro ou None",
        ),
        (
            "locateOnScreen('btn.png', confidence=0.8)",
            "Busca com tolerancia (requer OpenCV)",
            "confidence: 0.0 a 1.0 (padrao: nenhum)",
        ),
        (
            "locateOnScreen('btn.png', grayscale=True)",
            "Busca em escala de cinza (mais rapido)",
            "Util quando a cor nao importa",
        ),
    ]

    for func, desc, retorno in funcoes:
        print(f"  pyautogui.{func}")
        print(f"    {desc}")
        print(f"    {retorno}\n")

    # Exemplo pratico (comentado pois precisa de imagem real)
    print("Exemplo pratico de uso:\n")
    print("  # Salvar screenshot de um botao como 'botao_enviar.png'")
    print("  # Depois usar para localizar e clicar:")
    print()
    print("  posicao = pyautogui.locateOnScreen('botao_enviar.png')")
    print("  if posicao:")
    print("      centro = pyautogui.center(posicao)")
    print("      pyautogui.click(centro)")
    print("      print('Botao encontrado e clicado!')")
    print("  else:")
    print("      print('Botao nao encontrado na tela')")
    print()


def criar_imagem_referencia():
    """Mostra como criar imagens de referencia para localizacao."""
    print("=== Criar Imagens de Referencia ===\n")

    print("Metodo 1: Capturar regiao da tela\n")
    print("  # Capturar a regiao do botao")
    print("  regiao = pyautogui.screenshot(region=(100, 200, 80, 30))")
    print("  regiao.save('botao_referencia.png')")
    print()

    print("Metodo 2: Usar ferramenta de screenshot do SO\n")
    print("  - Windows: Ferramenta de Recorte (Win+Shift+S)")
    print("  - macOS: Cmd+Shift+4")
    print("  - Linux: gnome-screenshot -a")
    print()

    print("Metodo 3: Script para capturar interativamente\n")

    # Capturar uma regiao de exemplo
    print("Capturando regiao de exemplo (200x100 do canto)...")
    os.makedirs("referencias", exist_ok=True)
    regiao = pyautogui.screenshot(region=(0, 0, 200, 100))
    regiao.save("referencias/exemplo_referencia.png")
    print("Salvo em: referencias/exemplo_referencia.png")
    print()

    print("Dicas para boas imagens de referencia:")
    print("  1. Capture apenas o elemento (sem fundo extra)")
    print("  2. Use o tamanho exato do elemento")
    print("  3. Evite sombras e efeitos que mudam")
    print("  4. Teste com confidence=0.8 se houver variacoes")
    print()


def main():
    """Executa todas as demonstracoes."""
    print("=" * 60)
    print("  EXEMPLO 03 - Capturas de Tela com PyAutoGUI")
    print("=" * 60)
    print()

    screenshot_completa()
    screenshot_regiao()
    verificar_pixel()
    localizar_na_tela()
    criar_imagem_referencia()

    print("\n" + "=" * 60)
    print("  Exemplo concluido!")
    print("=" * 60)


if __name__ == "__main__":
    main()
