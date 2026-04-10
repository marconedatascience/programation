"""
Modulo 03 - Exemplo 04: Caixas de Dialogo com PyAutoGUI
=========================================================
Aprenda a usar caixas de dialogo para interagir com o usuario:
alertas, confirmacoes, inputs e senhas.

NOTA: Este exemplo requer um ambiente grafico (nao funciona em
servidores sem interface grafica).

Execute: python modulo_03_pyautogui/exemplos/04_caixas_dialogo.py
"""



def demonstrar_alert():
    """Demonstra caixa de alerta."""
    print("=== Caixa de Alerta ===\n")

    print("Codigo:")
    print("  pyautogui.alert(")
    print("      text='Processo concluido com sucesso!',")
    print("      title='Sucesso',")
    print("      button='OK'")
    print("  )")
    print()
    print("  -> Exibe uma mensagem com botao OK")
    print("  -> Retorna o texto do botao clicado ('OK')")
    print()


def demonstrar_confirm():
    """Demonstra caixa de confirmacao."""
    print("=== Caixa de Confirmacao ===\n")

    print("Codigo:")
    print("  resultado = pyautogui.confirm(")
    print("      text='Deseja continuar com a operacao?',")
    print("      title='Confirmacao',")
    print("      buttons=['Sim', 'Nao', 'Cancelar']")
    print("  )")
    print()
    print("  if resultado == 'Sim':")
    print("      print('Usuario confirmou!')")
    print("  elif resultado == 'Nao':")
    print("      print('Usuario negou.')")
    print("  else:")
    print("      print('Usuario cancelou.')")
    print()


def demonstrar_prompt():
    """Demonstra caixa de input de texto."""
    print("=== Caixa de Input de Texto ===\n")

    print("Codigo:")
    print("  nome = pyautogui.prompt(")
    print("      text='Digite seu nome:',")
    print("      title='Cadastro',")
    print("      default='Visitante'")
    print("  )")
    print()
    print("  if nome is not None:")
    print("      print(f'Nome digitado: {nome}')")
    print("  else:")
    print("      print('Usuario cancelou.')")
    print()


def demonstrar_password():
    """Demonstra caixa de input de senha."""
    print("=== Caixa de Input de Senha ===\n")

    print("Codigo:")
    print("  senha = pyautogui.password(")
    print("      text='Digite sua senha:',")
    print("      title='Autenticacao',")
    print("      mask='*'")
    print("  )")
    print()
    print("  if senha is not None:")
    print("      print('Senha capturada com sucesso')")
    print("  else:")
    print("      print('Usuario cancelou.')")
    print()


def exemplo_pratico_fluxo():
    """Mostra um exemplo pratico de fluxo com caixas de dialogo."""
    print("=== Exemplo Pratico: Fluxo de Cadastro ===\n")

    print("Codigo de um fluxo completo de cadastro:\n")

    codigo = '''
import pyautogui

def cadastro_com_dialogo():
    """Fluxo de cadastro usando caixas de dialogo."""

    # Boas-vindas
    pyautogui.alert(
        text="Bem-vindo ao sistema de cadastro!",
        title="Bem-vindo"
    )

    # Coletar nome
    nome = pyautogui.prompt(
        text="Digite seu nome completo:",
        title="Cadastro - Nome"
    )
    if nome is None:
        pyautogui.alert("Cadastro cancelado.", "Aviso")
        return

    # Coletar e-mail
    email = pyautogui.prompt(
        text="Digite seu e-mail:",
        title="Cadastro - E-mail"
    )
    if email is None:
        pyautogui.alert("Cadastro cancelado.", "Aviso")
        return

    # Coletar senha
    senha = pyautogui.password(
        text="Crie uma senha:",
        title="Cadastro - Senha"
    )
    if senha is None:
        pyautogui.alert("Cadastro cancelado.", "Aviso")
        return

    # Selecionar tipo de conta
    tipo = pyautogui.confirm(
        text="Selecione o tipo de conta:",
        title="Cadastro - Tipo",
        buttons=["Pessoal", "Empresarial", "Cancelar"]
    )
    if tipo == "Cancelar":
        pyautogui.alert("Cadastro cancelado.", "Aviso")
        return

    # Confirmar dados
    resumo = (
        f"Nome: {nome}\\n"
        f"E-mail: {email}\\n"
        f"Tipo: {tipo}\\n\\n"
        f"Confirma o cadastro?"
    )

    confirmacao = pyautogui.confirm(
        text=resumo,
        title="Confirmar Cadastro",
        buttons=["Confirmar", "Cancelar"]
    )

    if confirmacao == "Confirmar":
        pyautogui.alert(
            text=f"Cadastro realizado com sucesso!\\nBem-vindo, {nome}!",
            title="Sucesso"
        )
    else:
        pyautogui.alert("Cadastro cancelado.", "Aviso")
'''

    print(codigo)


def main():
    """Executa todas as demonstracoes."""
    print("=" * 60)
    print("  EXEMPLO 04 - Caixas de Dialogo com PyAutoGUI")
    print("=" * 60)
    print()

    print("NOTA: As caixas de dialogo requerem interface grafica.")
    print("Este exemplo mostra o codigo e explica cada funcao.\n")

    demonstrar_alert()
    demonstrar_confirm()
    demonstrar_prompt()
    demonstrar_password()
    exemplo_pratico_fluxo()

    print("\n" + "=" * 60)
    print("  Exemplo concluido!")
    print("=" * 60)


if __name__ == "__main__":
    main()
