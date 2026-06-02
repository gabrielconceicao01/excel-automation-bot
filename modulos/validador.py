# modulos/validador.py
# Responsável por validar e-mail e telefone antes do envio

import re

def validar_email(email):
    """
    Verifica se o e-mail tem formato válido.
    Retorna True se válido, False se inválido.
    
    Exemplos válidos:
    - usuario@email.com
    - nome.sobrenome@empresa.com.br
    
    Exemplos inválidos:
    - usuario@ (falta domínio)
    - @email.com (falta usuário)
    - usuario@email (falta .com)
    """
    
    # Se o email estiver vazio ou não for texto, já é inválido
    if not email or not isinstance(email, str):
        return False
    
    # Expressão regular para validar e-mail (padrão simples mas eficaz)
    # ^ = começo da linha
    # [a-zA-Z0-9._%+-] = letras, números, pontos, etc permitidos
    # @ = arroba obrigatório
    # [a-zA-Z0-9.-] = domínio (ex: gmail, hotmail)
    # \. = ponto obrigatório
    # [a-zA-Z]{2,} = extensão (com, br, org) com pelo menos 2 letras
    # $ = fim da linha
    padrao_email = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    # re.match tenta encaixar o padrão no email
    # Se encontrar, retorna um objeto (verdadeiro)
    # Se não encontrar, retorna None (falso)
    if re.match(padrao_email, email):
        return True
    else:
        return False


def validar_telefone(telefone):
    """
    Verifica se o telefone tem formato válido para WhatsApp.
    Retorna True se válido, False se inválido.
    
    Formato esperado: 5511999998888
    - 55 = código do Brasil
    - 11 = DDD (São Paulo)
    - 999998888 = número com 8 ou 9 dígitos
    
    
    Exemplos válidos:
    - 5511999998888
    - 5521999997777
    - 5531999996666
    
    Exemplos inválidos:
    - 1199998888 (falta 55)
    - 5511 (número incompleto)
    - abc123def (letras)
    """
    
    # Se telefone estiver vazio ou não for texto
    if not telefone or not isinstance(telefone, str):
        return False
    
    # Remove espaços, traços, parênteses (limpeza)
    telefone_limpo = re.sub(r'[\s\(\)\-]', '', telefone)
    
    # Verifica se tem exatamente 13 dígitos (55 + DDD + número)
    # 55 = 2 dígitos, DDD = 2 dígitos, número = 8 ou 9 dígitos
    # Total pode ser 12 (se número tiver 8 dígitos) ou 13 (se número tiver 9)
    if len(telefone_limpo) not in [12, 13]:
        return False
    
    # Verifica se começa com 55 (código do Brasil)
    if not telefone_limpo.startswith('55'):
        return False
    
    # Verifica se só tem números
    if not telefone_limpo.isdigit():
        return False
    
    return True


def validar_contato(nome, email, telefone):
    """
    Valida um contato completo.
    Retorna um dicionário com os resultados.
    """
    
    resultado = {
        'nome': nome,
        'email': email,
        'telefone': telefone,
        'email_valido': validar_email(email),
        'telefone_valido': validar_telefone(telefone),
        'contato_valido': False  # começa falso
    }
    
    # Contato é válido se tiver pelo menos UM meio de contato válido
    # (e-mail válido OU telefone válido)
    if resultado['email_valido'] or resultado['telefone_valido']:
        resultado['contato_valido'] = True
    
    return resultado


# ========== PARTE DE TESTE (roda só se executar este arquivo direto) ==========
if __name__ == "__main__":
    print("=" * 60)
    print("🧪 TESTANDO O VALIDADOR")
    print("=" * 60)
    
    # Lista de testes
    testes = [
        ("joao@email.com", "5511999998888", "Válido completo"),
        ("email_invalido", "5511999998888", "Email inválido"),
        ("maria@teste.com", "123", "Telefone inválido"),
        ("", "5511999998888", "Email vazio"),
        ("ana@site.com.br", "5521999997777", "Válido com email .br"),
        ("usuario@", "5531999996666", "Email sem domínio"),
    ]
    
    print("\n📋 Resultados dos testes:\n")
    
    for email, telefone, descricao in testes:
        email_valido = validar_email(email)
        telefone_valido = validar_telefone(telefone)
        
        print(f"Teste: {descricao}")
        print(f"  Email: '{email}' → {'✅ Válido' if email_valido else '❌ Inválido'}")
        print(f"  Telefone: '{telefone}' → {'✅ Válido' if telefone_valido else '❌ Inválido'}")
        print()
    
    # Teste do validar_contato completo
    print("=" * 60)
    print("📦 Teste do validar_contato completo:")
    print("=" * 60)
    
    contato_teste = validar_contato("João Silva", "joao@email.com", "5511999998888")
    for chave, valor in contato_teste.items():
        print(f"  {chave}: {valor}")
    
    print("\n" + "=" * 60)
    print("✅ TESTES FINALIZADOS!")
    print("=" * 60)