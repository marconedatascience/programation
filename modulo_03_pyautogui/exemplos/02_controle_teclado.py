"""
Modulo 03 - Exemplo 02: Controle do Teclado com PyAutoGUI
==========================================================
Aprenda a controlar o teclado: digitar texto, usar atalhos
e pressionar teclas especiais.

Execute: python modulo_03_pyautogui/exemplos/02_controle_teclado.py
"""



def digitar_texto():
    """Demonstra como digitar texto."""
    print("=== Digitar Texto ===\n")

    print("Funcoes para digitar texto:\n")

    # typewrite - digita caractere por caractere (somente ASCII)
    print("1. typewrite() - Digita caractere por caractere")
    print("   Codigo: pyautogui.typewrite('Hello World', interval=0.05)")
    print("   - Somente caracteres ASCII")
    print("   - Parametro interval: delay entre caracteres\n")

    # write - alias para typewrite
    print("2. write() - Alias para typewrite")
    print("   Codigo: pyautogui.write('Hello')\n")

    # hotkey - combinacao de teclas
    print("3. hotkey() - Pressiona combinacao de teclas")
    print("   Codigo: pyautogui.hotkey('ctrl', 'a')  # Selecionar tudo\n")

    # press - pressiona uma unica tecla
    print("4. press() - Pressiona uma tecla")
    print("   Codigo: pyautogui.press('enter')\n")

    # keyDown/keyUp - manter tecla pressionada
    print("5. keyDown() / keyUp() - Manter tecla pressionada")
    print("   Codigo: pyautogui.keyDown('shift')")
    print("           pyautogui.press('a')  # Digita 'A'")
    print("           pyautogui.keyUp('shift')")
    print()


def atalhos_comuns():
    """Lista atalhos de teclado comuns para automacao."""
    print("=== Atalhos de Teclado Comuns ===\n")

    atalhos = [
        ("ctrl+c", "Copiar"),
        ("ctrl+v", "Colar"),
        ("ctrl+x", "Recortar"),
        ("ctrl+z", "Desfazer"),
        ("ctrl+y", "Refazer"),
        ("ctrl+a", "Selecionar tudo"),
        ("ctrl+s", "Salvar"),
        ("ctrl+n", "Novo"),
        ("ctrl+o", "Abrir"),
        ("ctrl+p", "Imprimir"),
        ("ctrl+f", "Buscar"),
        ("ctrl+w", "Fechar aba"),
        ("alt+tab", "Alternar janelas"),
        ("alt+f4", "Fechar programa"),
        ("ctrl+shift+esc", "Gerenciador de tarefas"),
        ("win+d", "Mostrar desktop"),
        ("win+e", "Abrir explorador de arquivos"),
        ("ctrl+shift+n", "Nova pasta (explorador)"),
    ]

    print(f"{'Atalho':<25} {'Acao'}")
    print("-" * 50)
    for atalho, acao in atalhos:
        print(f"  {atalho:<23} {acao}")

    print("\nExemplo de uso:")
    print("  pyautogui.hotkey('ctrl', 'c')  # Copiar")
    print("  pyautogui.hotkey('ctrl', 'v')  # Colar")
    print()


def teclas_especiais():
    """Lista teclas especiais disponiveis no PyAutoGUI."""
    print("=== Teclas Especiais ===\n")

    teclas = {
        "Navegacao": [
            "up", "down", "left", "right",
            "home", "end", "pageup", "pagedown",
        ],
        "Edicao": [
            "backspace", "delete", "insert",
            "tab", "enter", "space",
        ],
        "Funcao": [
            "f1", "f2", "f3", "f4", "f5", "f6",
            "f7", "f8", "f9", "f10", "f11", "f12",
        ],
        "Modificadores": ["shift", "ctrl", "alt", "win", "command"],
        "Outros": ["escape", "capslock", "numlock", "printscreen", "pause"],
    }

    for categoria, lista in teclas.items():
        print(f"  {categoria}:")
        print(f"    {', '.join(lista)}")
        print()

    print("Exemplo de uso:")
    print("  pyautogui.press('f5')       # Atualizar pagina")
    print("  pyautogui.press('escape')   # Cancelar/Fechar")
    print("  pyautogui.press('tab')      # Proximo campo")
    print()


def exemplo_pratico_notepad():
    """Exemplo pratico: simular digitacao em um editor de texto."""
    print("=== Exemplo Pratico: Simulacao de Editor de Texto ===\n")

    print("Este exemplo mostra como seria automatizar um editor de texto.")
    print("Em um cenario real, voce abriria o editor primeiro.\n")

    # Simular os passos (sem executar de verdade)
    passos = [
        ("Abrir editor", "pyautogui.hotkey('win', 'r')  # Abrir Executar"),
        ("Digitar nome", "pyautogui.typewrite('notepad', interval=0.05)"),
        ("Pressionar Enter", "pyautogui.press('enter')"),
        ("Esperar abrir", "import time; time.sleep(2)"),
        ("Digitar titulo", "pyautogui.typewrite('=== Relatorio ===', interval=0.03)"),
        ("Nova linha", "pyautogui.press('enter')"),
        ("Digitar conteudo", "pyautogui.typewrite('Conteudo do relatorio...')"),
        ("Selecionar tudo", "pyautogui.hotkey('ctrl', 'a')"),
        ("Salvar", "pyautogui.hotkey('ctrl', 's')"),
    ]

    print("Passos para automatizar o Notepad:")
    for i, (descricao, codigo) in enumerate(passos, 1):
        print(f"  {i}. {descricao}")
        print(f"     {codigo}\n")


def exemplo_pratico_preenchimento():
    """Exemplo pratico: preencher campos sequencialmente com Tab."""
    print("=== Exemplo Pratico: Preenchimento com Tab ===\n")

    print("Tecnica comum: usar Tab para navegar entre campos.\n")

    # Dados para preencher
    campos = [
        ("Nome", "Marcone Silva"),
        ("E-mail", "marcone@exemplo.com"),
        ("Telefone", "(11) 99999-0000"),
        ("Cidade", "Sao Paulo"),
        ("Estado", "SP"),
    ]

    print("Codigo para preencher formulario sequencial:\n")
    print("import pyautogui")
    print("import time")
    print()
    print("# Clicar no primeiro campo")
    print("pyautogui.click(300, 200)")
    print("time.sleep(0.5)")
    print()

    for campo, valor in campos:
        print(f"# Preencher {campo}")
        print(f"pyautogui.typewrite('{valor}', interval=0.02)")
        print("pyautogui.press('tab')  # Ir para proximo campo")
        print()

    print("# Enviar formulario")
    print("pyautogui.press('enter')")


def main():
    """Executa todas as demonstracoes."""
    print("=" * 60)
    print("  EXEMPLO 02 - Controle do Teclado com PyAutoGUI")
    print("=" * 60)
    print()

    digitar_texto()
    atalhos_comuns()
    teclas_especiais()
    exemplo_pratico_notepad()
    exemplo_pratico_preenchimento()

    print("\n" + "=" * 60)
    print("  Exemplo concluido!")
    print("=" * 60)


if __name__ == "__main__":
    main()
