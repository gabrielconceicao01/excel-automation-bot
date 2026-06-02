# modulos/gmail_controller.py
# Controlador de Gmail - MODO SIMULAÇÃO

import time

# ⚠️ IMPORTANTE: Mude para False quando quiser enviar de verdade
MODO_SIMULACAO = True

def enviar_email(email_destino, assunto, corpo, nome_contato):
    """
    Simula o envio de e-mail via Gmail.
    Se MODO_SIMULACAO = True, só mostra na tela (não envia)
    Se MODO_SIMULACAO = False, envia de verdade
    """
    
    # Verifica se o email é válido
    if not email_destino or '@' not in email_destino:
        return {
            'sucesso': False,
            'mensagem': f"Email inválido: {email_destino}"
        }
    
    # Simula um pequeno delay
    time.sleep(0.5)
    
    if MODO_SIMULACAO:
        # 🔵 MODO SIMULAÇÃO - só mostra na tela
        print(f"  🔵 [SIMULAÇÃO GMAIL] Enviaria para: {nome_contato}")
        print(f"     Email: {email_destino}")
        print(f"     Assunto: {assunto}")
        print(f"     Corpo: {corpo[:50]}...")
        return {
            'sucesso': True,
            'mensagem': f"[SIMULAÇÃO] Email enviado para {nome_contato}"
        }
    else:
        # 🟢 MODO REAL - aqui entra o código verdadeiro (depois implementamos)
        print(f"  🟢 [GMAIL REAL] Enviando para {nome_contato}...")
        return {
            'sucesso': True,
            'mensagem': f"Email real enviado para {nome_contato}"
        }


def enviar_lote_email(lista_contatos, assunto, corpo):
    """
    Envia email para uma lista de contatos
    Retorna lista com resultados
    """
    
    resultados = []
    
    for contato in lista_contatos:
        email = contato.get('email', '')
        nome = contato.get('nome', 'Sem nome')
        
        print(f"\n📧 Processando Email para: {nome}")
        
        resultado = enviar_email(email, assunto, corpo, nome)
        resultado['contato'] = nome
        resultado['email'] = email
        resultados.append(resultado)
        
        # Pequena pausa entre envios
        time.sleep(0.5)
    
    return resultados


# ========== TESTE DO MÓDULO ==========
if __name__ == "__main__":
    print("=" * 50)
    print("🧪 TESTANDO GMAIL SIMULADO")
    print("=" * 50)
    print(f"Modo simulação: {'ATIVADO 🔵' if MODO_SIMULACAO else 'DESATIVADO 🟢'}")
    print("=" * 50)
    
    # Lista de teste
    contatos_teste = [
        {'nome': 'João Teste', 'email': 'joao@teste-fake.com'},
        {'nome': 'Maria Fake', 'email': 'maria@teste-fake.com'},
        {'nome': 'Email Inválido', 'email': 'email_invalido'},
    ]
    
    assunto_teste = "Teste de Automação"
    corpo_teste = "Olá! Este é um teste do seu sistema automático de envio de emails."
    
    resultados = enviar_lote_email(contatos_teste, assunto_teste, corpo_teste)
    
    print("\n" + "=" * 50)
    print("📊 RESUMO DOS ENVIOS")
    print("=" * 50)
    
    for resultado in resultados:
        status = "✅" if resultado['sucesso'] else "❌"
        print(f"{status} {resultado['contato']}: {resultado['mensagem']}")
    
    print("=" * 50)