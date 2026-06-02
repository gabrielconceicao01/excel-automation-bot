# teste_integracao.py
# Integração: Excel + Validador

import pandas as pd
from pathlib import Path
from modulos.validador import validar_contato

def ler_e_validar_contatos(caminho_excel):
    """
    Lê o Excel e valida todos os contatos
    Retorna lista com resultados e separa válidos/inválidos
    """
    
    # Verifica se arquivo existe
    if not Path(caminho_excel).exists():
        print(f"❌ Arquivo não encontrado: {caminho_excel}")
        return None, None, None
    
    try:
        # Lê o Excel
        df = pd.read_excel(caminho_excel)
        print(f"📖 Lido {len(df)} contatos do Excel")
    except Exception as erro:
        print(f"❌ Erro ao ler Excel: {erro}")
        return None, None, None
    
    # Listas para separar os contatos
    contatos_validos = []   # Tem pelo menos um meio de contato bom
    contatos_invalidos = [] # Email E telefone estão errados
    detalhes_validacao = [] # Guarda todos os resultados
    
    # Valida cada contato
    for indice, linha in df.iterrows():
        nome = linha.get('nome', '')
        email = linha.get('email', '')
        telefone = str(linha.get('telefone', ''))
        
        # Valida o contato usando nosso módulo
        resultado = validar_contato(nome, email, telefone)
        
        # Adiciona o número da linha no Excel (linha 2 = primeiro dado, porque linha 1 é cabeçalho)
        resultado['linha_excel'] = indice + 2
        detalhes_validacao.append(resultado)
        
        # Separa em válidos e inválidos
        if resultado['contato_valido']:
            contatos_validos.append(resultado)
        else:
            contatos_invalidos.append(resultado)
    
    return detalhes_validacao, contatos_validos, contatos_invalidos


def mostrar_relatorio(validos, invalidos):
    """
    Mostra relatório organizado na tela
    """
    print("\n" + "=" * 60)
    print("📊 RELATÓRIO DE VALIDAÇÃO")
    print("=" * 60)
    
    print(f"\n✅ CONTATOS VÁLIDOS: {len(validos)}")
    print("-" * 40)
    for contato in validos:
        print(f"  📌 {contato['nome']}")
        print(f"     Email: {contato['email']} ({'✔' if contato['email_valido'] else '✘'})")
        print(f"     Telefone: {contato['telefone']} ({'✔' if contato['telefone_valido'] else '✘'})")
        print()
    
    print(f"\n❌ CONTATOS INVÁLIDOS: {len(invalidos)}")
    print("-" * 40)
    for contato in invalidos:
        print(f"  📌 {contato['nome']} (Linha {contato['linha_excel']})")
        print(f"     Email: {contato['email']} → {'✅ válido' if contato['email_valido'] else '❌ inválido'}")
        print(f"     Telefone: {contato['telefone']} → {'✅ válido' if contato['telefone_valido'] else '❌ inválido'}")
        print()


def salvar_excel_resultado(validos, invalidos):
    """
    Salva dois Excel separados: válidos e inválidos
    """
    
    # Converte listas para DataFrame (tabela)
    if validos:
        df_validos = pd.DataFrame(validos)
        # Remove colunas que não precisa no Excel final
        colunas_para_salvar = ['nome', 'email', 'telefone', 'email_valido', 'telefone_valido']
        df_validos = df_validos[colunas_para_salvar]
        df_validos.to_excel('saida/contatos_validos.xlsx', index=False)
        print(f"💾 Salvos {len(validos)} contatos válidos em: saida/contatos_validos.xlsx")
    
    if invalidos:
        df_invalidos = pd.DataFrame(invalidos)
        colunas_para_salvar = ['nome', 'email', 'telefone', 'linha_excel', 'email_valido', 'telefone_valido']
        df_invalidos = df_invalidos[colunas_para_salvar]
        df_invalidos.to_excel('saida/contatos_invalidos.xlsx', index=False)
        print(f"💾 Salvos {len(invalidos)} contatos inválidos em: saida/contatos_invalidos.xlsx")


# ========== PROGRAMA PRINCIPAL ==========
if __name__ == "__main__":
    print("=" * 60)
    print("🚀 INTEGRAÇÃO: EXCEL + VALIDADOR")
    print("=" * 60)
    
    # Caminho do Excel fake que criamos antes
    arquivo_excel = 'entrada/contatos_fakes.xlsx'
    
    # Passo 1: Ler e validar
    detalhes, validos, invalidos = ler_e_validar_contatos(arquivo_excel)
    
    if detalhes is None:
        print("❌ Não foi possível continuar. Verifique o arquivo Excel.")
    else:
        # Passo 2: Mostrar relatório
        mostrar_relatorio(validos, invalidos)
        
        # Passo 3: Salvar Excel com resultados
        salvar_excel_resultado(validos, invalidos)
        
        print("\n" + "=" * 60)
        print("✅ INTEGRAÇÃO FINALIZADA COM SUCESSO!")
        print("=" * 60)