# main.py - Primeiro teste (apenas leitura de Excel fake)

import pandas as pd
from pathlib import Path

def criar_excel_fake():
    """Cria um arquivo Excel fake para teste"""
    
    # Dados fakes para teste
    dados_fakes = {
        'nome': ['João Teste', 'Maria Fake', 'Carlos Invalido', 'Ana Valida'],
        'email': ['joao@teste-fake.com', 'maria@teste-fake.com', 'email_invalido', 'ana@teste.com'],
        'telefone': ['5511999998888', '5521999997777', '123', '5531999996666'],
        'status': ['pendente', 'pendente', 'pendente', 'pendente']
    }
    
    # Criar DataFrame
    df = pd.DataFrame(dados_fakes)
    
    # Salvar na pasta entrada
    caminho_arquivo = Path('entrada/contatos_fakes.xlsx')
    caminho_arquivo.parent.mkdir(parents=True, exist_ok=True)
    df.to_excel(caminho_arquivo, index=False)
    
    print(f"✅ Excel fake criado em: {caminho_arquivo}")
    return caminho_arquivo

def ler_excel(caminho):
    """Lê o Excel e mostra na tela"""
    
    if not Path(caminho).exists():
        print(f"❌ Arquivo não encontrado: {caminho}")
        return None
    
    try:
        df = pd.read_excel(caminho)
        print(f"\n📊 Conteúdo do Excel:")
        print(df.to_string())
        print(f"\n✅ Total de contatos: {len(df)}")
        return df
    except Exception as erro:
        print(f"❌ Erro ao ler Excel: {erro}")
        return None

# Programa principal
if __name__ == "__main__":
    print("=" * 50)
    print("🚀 TESTE 1 - CRIAR E LER EXCEL FAKE")
    print("=" * 50)
    
    # Passo 1: Criar Excel fake
    arquivo = criar_excel_fake()
    
    # Passo 2: Ler o Excel
    dados = ler_excel(arquivo)
    
    print("\n" + "=" * 50)
    print("✅ TESTE FINALIZADO COM SUCESSO!")
    print("=" * 50)