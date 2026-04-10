"""
Modulo 02 - Exercicio 02: Preencher Formulario de Contato
==========================================================
Objetivo: Preencher automaticamente um formulario de contato
completo com todos os campos.

Instrucoes:
1. O script cria uma pagina HTML com um formulario de contato
2. Preencha todos os campos automaticamente
3. Envie o formulario
4. Verifique se o envio foi bem-sucedido

Execute: python modulo_02_playwright/exercicios/exercicio_02.py
"""

from playwright.sync_api import sync_playwright


def exercicio_formulario_contato():
    """
    Exercicio: Preencher e enviar um formulario de contato.
    """
    print("=== Exercicio 02: Formulario de Contato ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Criar formulario de contato
        page.set_content("""
        <html>
        <head>
            <style>
                body { font-family: Arial; max-width: 600px; margin: 40px auto;
                       padding: 0 20px; }
                .form-group { margin: 15px 0; }
                label { display: block; margin-bottom: 5px; font-weight: bold; }
                input, select, textarea {
                    width: 100%; padding: 8px; border: 1px solid #ddd;
                    border-radius: 4px; box-sizing: border-box;
                }
                textarea { height: 100px; }
                button { background: #4CAF50; color: white; padding: 12px 24px;
                         border: none; border-radius: 4px; cursor: pointer;
                         font-size: 16px; }
                .sucesso { color: green; padding: 10px; background: #e8f5e9;
                           border-radius: 4px; margin-top: 10px; }
            </style>
        </head>
        <body>
            <h1>Formulario de Contato</h1>
            <form id="contato">
                <div class="form-group">
                    <label for="nome">Nome Completo:</label>
                    <input type="text" id="nome" name="nome" required>
                </div>
                <div class="form-group">
                    <label for="email">E-mail:</label>
                    <input type="email" id="email" name="email" required>
                </div>
                <div class="form-group">
                    <label for="telefone">Telefone:</label>
                    <input type="tel" id="telefone" name="telefone">
                </div>
                <div class="form-group">
                    <label for="assunto">Assunto:</label>
                    <select id="assunto" name="assunto">
                        <option value="">Selecione...</option>
                        <option value="duvida">Duvida</option>
                        <option value="sugestao">Sugestao</option>
                        <option value="reclamacao">Reclamacao</option>
                        <option value="elogio">Elogio</option>
                    </select>
                </div>
                <div class="form-group">
                    <label for="mensagem">Mensagem:</label>
                    <textarea id="mensagem" name="mensagem" required></textarea>
                </div>
                <div class="form-group">
                    <input type="checkbox" id="newsletter" name="newsletter">
                    <label for="newsletter" style="display:inline">
                        Desejo receber a newsletter
                    </label>
                </div>
                <button type="submit">Enviar Mensagem</button>
            </form>
            <div id="resultado"></div>
            <script>
                document.getElementById('contato').addEventListener('submit', (e) => {
                    e.preventDefault();
                    const dados = new FormData(e.target);
                    let resumo = '';
                    dados.forEach((v, k) => { resumo += k + ': ' + v + '\\n'; });
                    document.getElementById('resultado').innerHTML =
                        '<div class="sucesso">' +
                        '<h3>Mensagem enviada com sucesso!</h3>' +
                        '<pre>' + resumo + '</pre></div>';
                });
            </script>
        </body>
        </html>
        """)

        # Dados para preencher o formulario
        dados_contato = {
            "nome": "Maria Oliveira Santos",
            "email": "maria.santos@exemplo.com",
            "telefone": "(11) 98765-4321",
            "assunto": "sugestao",
            "mensagem": (
                "Gostaria de sugerir a inclusao de mais exemplos praticos "
                "no curso de automacao. Os exemplos existentes sao otimos, "
                "mas seria bom ter mais casos de uso do dia a dia."
            ),
        }

        # Preencher o formulario
        print("Preenchendo formulario de contato...\n")

        for campo, valor in dados_contato.items():
            if campo == "assunto":
                page.select_option(f"#{campo}", valor)
            else:
                page.fill(f"#{campo}", valor)
            print(f"  {campo}: {valor}")

        # Marcar newsletter
        page.check("#newsletter")
        print("  newsletter: marcado")

        # Enviar formulario
        print("\nEnviando formulario...")
        page.click('button[type="submit"]')

        # Verificar resultado
        page.wait_for_selector(".sucesso")
        resultado = page.inner_text("#resultado")
        print(f"\nResultado:\n{resultado}")

        # Capturar screenshot do resultado
        page.screenshot(path="exercicio02_resultado.png")
        print("Screenshot salva: exercicio02_resultado.png")

        browser.close()


if __name__ == "__main__":
    exercicio_formulario_contato()
