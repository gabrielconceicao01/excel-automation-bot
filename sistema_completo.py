# sistema_completo.py
# SISTEMA COMPLETO DE AUTOMAÇÃO
# Excel + Validador + WhatsApp + Gmail + Timer de 3 segundos

import pandas as pd
import time
from pathlib import Path
from modulos.validador import validar_contato
from modulos.whatsapp_controller import enviar_whatsapp
from modulos.gmail_controller import enviar_email

# CONFIGURAÇÕES
INTERVALO_SEGUNDOS = 3  # A cada 3 segundos envia UMA mensagem
MODO_SIMULACAO = True    # True = só testa, False = envia de verdade

def carregar_contatos_validos(caminho_excel):
    """
    Carrega apenas os contatos válidos do Excel
    """
    if not Path(caminho_excel).exists():
        print(f"❌ Arquivo não encontrado: {caminho_excel}")
        return []
    
    try:
        df = pd.read_excel(caminho_excel)
    except Exception as erro:
        print(f"❌ Erro ao ler Excel: {erro}")
        return []
    
    contatos_validos = []
    
    for indice, linha in df.iterrows():
        nome = linha.get('nome', '')
        email = linha.get('email', '')
        telefone = str(linha.get('telefone', ''))
        
        # Valida o contato
        resultado = validar_contato(nome, email, telefone)
        
        # Só adiciona se tiver pelo menos UM meio de contato válido
        if resultado['contato_valido']:
            contatos_validos.append({
                'nome': nome,
                'email': email,
                'telefone': telefone,
                'email_valido': resultado['email_valido'],
                'telefone_valido': resultado['telefone_valido'],
                'linha_excel': indice + 2
            })
    
    return contatos_validos


def enviar_mensagens_contato(contato):
    """
    Envia mensagens para UM contato (whatsapp e/ou email)
    Retorna dicionário com resultados
    """
    
    nome = contato['nome']
    resultados = {
        'contato': nome,
        'whatsapp_enviado': False,
        'email_enviado': False,
        'mensagens': []
    }
    
    # Mensagem padrão
    mensagem = f"Olá {nome}! Este é um teste automático do seu sistema de automação."
    assunto = "Teste de Automação - Mensagem Automática"
    
    print(f"\n{'='*50}")
    print(f"📨 Processando: {nome}")
    print(f"{'='*50}")
    
    # Tenta enviar WhatsApp se telefone for válido
    if contato['telefone_valido']:
        resultado_whats = enviar_whatsapp(contato['telefone'], mensagem, nome)
        resultados['whatsapp_enviado'] = resultado_whats['sucesso']
        resultados['mensagens'].append(f"WhatsApp: {resultado_whats['mensagem']}")
    else:
        print(f"  ⏭️ Pulando WhatsApp (telefone inválido)")
    
    # Pequena pausa entre WhatsApp e Email
    time.sleep(1)
    
    # Tenta enviar Email se email for válido
    if contato['email_valido']:
        resultado_email = enviar_email(contato['email'], assunto, mensagem, nome)
        resultados['email_enviado'] = resultado_email['sucesso']
        resultados['mensagens'].append(f"Email: {resultado_email['mensagem']}")
    else:
        print(f"  ⏭️ Pulando Email (email inválido)")
    
    return resultados


def processar_todos_contatos(contatos):
    """
    Processa todos os contatos respeitando o intervalo de 3 segundos
    """
    
    print("\n" + "="*60)
    print("🚀 INICIANDO PROCESSAMENTO DOS CONTATOS")
    print(f"📊 Total de contatos válidos: {len(contatos)}")
    print(f"⏱️  Intervalo entre mensagens: {INTERVALO_SEGUNDOS} segundos")
    print(f"🎭 Modo simulação: {'ATIVADO (nada será enviado)' if MODO_SIMULACAO else 'DESATIVADO (envios reais)'}")
    print("="*60)
    
    todos_resultados = []
    
    for i, contato in enumerate(contatos):
        print(f"\n🔄 Processando contato {i+1} de {len(contatos)}")
        
        # Envia mensagens para este contato
        resultado = enviar_mensagens_contato(contato)
        todos_resultados.append(resultado)
        
        # Mostra resumo rápido deste contato
        print(f"\n  📝 Resumo {contato['nome']}:")
        if resultado['whatsapp_enviado']:
            print(f"    ✅ WhatsApp: OK")
        if resultado['email_enviado']:
            print(f"    ✅ Email: OK")
        
        # Se NÃO for o último contato, aguarda o intervalo
        if i < len(contatos) - 1:
            print(f"\n⏳ Aguardando {INTERVALO_SEGUNDOS} segundos antes do próximo...")
            time.sleep(INTERVALO_SEGUNDOS)
    
    return todos_resultados


def mostrar_relatorio_final(resultados):
    """
    Mostra relatório final de todos os envios
    """
    
    print("\n" + "="*60)
    print("📊 RELATÓRIO FINAL")
    print("="*60)
    
    total_whatsapp = sum(1 for r in resultados if r['whatsapp_enviado'])
    total_email = sum(1 for r in resultados if r['email_enviado'])
    
    print(f"\n✅ WhatsApp enviados com sucesso: {total_whatsapp}")
    print(f"✅ Emails enviados com sucesso: {total_email}")
    
    print("\n📋 DETALHES POR CONTATO:")
    print("-"*40)
    
    for resultado in resultados:
        print(f"\n  📌 {resultado['contato']}:")
        for msg in resultado['mensagens']:
            print(f"     {msg}")


# ========== PROGRAMA PRINCIPAL ==========
if __name__ == "__main__":
    print("="*60)
    print("🤖 SISTEMA COMPLETO DE AUTOMAÇÃO")
    print("="*60)
    
    # Arquivo de entrada (pode mudar para seu arquivo real depois)
    arquivo_excel = 'entrada/contatos_fakes.xlsx'
    
    # Passo 1: Carregar contatos válidos
    print(f"\n📂 Lendo contatos de: {arquivo_excel}")
    contatos = carregar_contatos_validos(arquivo_excel)
    
    if not contatos:
        print("❌ Nenhum contato válido encontrado. Verifique o arquivo Excel.")
    else:
        print(f"✅ Encontrados {len(contatos)} contatos válidos:")
        for c in contatos:
            print(f"   - {c['nome']} (Email: {'OK' if c['email_valido'] else 'X'}, WhatsApp: {'OK' if c['telefone_valido'] else 'X'})")
        
        # Passo 2: Perguntar se quer continuar
        print("\n" + "="*60)
        resposta = input("🚀 Iniciar envio? (s/n): ").lower()
        
        if resposta == 's':
            # Passo 3: Processar todos os contatos
            resultados = processar_todos_contatos(contatos)
            
            # Passo 4: Mostrar relatório
            mostrar_relatorio_final(resultados)
            
            print("\n" + "="*60)
            print("✅ SISTEMA FINALIZADO COM SUCESSO!")
            print("="*60)
        else:
            print("❌ Envio cancelado pelo usuário.")