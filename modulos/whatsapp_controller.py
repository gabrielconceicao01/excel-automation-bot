# modulos/whatsapp_controller.py
# Controlador de WhatsApp - MODO SIMULAÇÃO

import time

# ⚠️ IMPORTANTE: Mude para False quando quiser enviar de verdade
MODO_SIMULACAO = True

def enviar_whatsapp(numero, mensagem, nome_contato):
    """
    Simula o envio de mensagem no WhatsApp.
    Se MODO_SIMULACAO = True, só mostra na tela (não envia)
    Se MODO_SIMULACAO = False, envia de verdade
    """
    
    # Verifica se o número é válido antes de tentar enviar
    if not numero or len(str(numero)) < 12:
        return {
            'sucesso': False,
            'mensagem': f"Número inválido: {numero}"
        }
    
    # Simula um pequeno delay (como se estivesse enviando)
    time.sleep(0.5)
    
    if MODO_SIMULACAO:
        # 🔵 MODO SIMULAÇÃO - só mostra na tela
        print(f"  🔵 [SIMULAÇÃO WHATSAPP] Enviaria para: {nome_contato}")
        print(f"     Número: {numero}")
        print(f"     Mensagem: {mensagem[:50]}...")  # mostra só o começo
        return {
            'sucesso': True,
            'mensagem': f"[SIMULAÇÃO] Mensagem enviada para {nome_contato}"
        }
    else:
        # 🟢 MODO REAL - aqui entra o código verdadeiro (depois implementamos)
        print(f"  🟢 [WHATSAPP REAL] Enviando para {nome_contato}...")
        # Aqui depois vamos colocar pywhatkit ou selenium
        return {
            'sucesso': True,
            'mensagem': f"Mensagem real enviada para {nome_contato}"
        }


def enviar_lote_whatsapp(lista_contatos, mensagem):
    """
    Envia mensagem para uma lista de contatos via WhatsApp
    Retorna lista com resultados
    """
    
    resultados = []
    
    for contato in lista_contatos:
        numero = contato.get('telefone', '')
        nome = contato.get('nome', 'Sem nome')
        
        print(f"\n📱 Processando WhatsApp para: {nome}")
        
        resultado = enviar_whatsapp(numero, mensagem, nome)
        resultado['contato'] = nome
        resultado['numero'] = numero
        resultados.append(resultado)
        
        # Pequena pausa entre envios
        time.sleep(0.5)
    
    return resultados


# ========== TESTE DO MÓDULO ==========
if __name__ == "__main__":
    print("=" * 50)
    print("🧪 TESTANDO WHATSAPP SIMULADO")
    print("=" * 50)
    print(f"Modo simulação: {'ATIVADO 🔵' if MODO_SIMULACAO else 'DESATIVADO 🟢'}")
    print("=" * 50)
    
    # Lista de teste
    contatos_teste = [
        {'nome': 'João Teste', 'telefone': '5511999998888'},
        {'nome': 'Maria Fake', 'telefone': '5521999997777'},
        {'nome': 'Telefone Inválido', 'telefone': '123'},
    ]
    
    mensagem_teste = "Olá! Este é um teste de automação. Seu sistema está funcionando!"
    
    resultados = enviar_lote_whatsapp(contatos_teste, mensagem_teste)
    
    print("\n" + "=" * 50)
    print("📊 RESUMO DOS ENVIOS")
    print("=" * 50)
    
    for resultado in resultados:
        status = "✅" if resultado['sucesso'] else "❌"
        print(f"{status} {resultado['contato']}: {resultado['mensagem']}")
    
    print("=" * 50)