import requests
import sys

def buscar_cep_por_estado(estado):
    """Busca CEPs de um estado específico"""
    url = f"https://viacep.com.br/ws/{estado}/json/"
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Erro ao buscar CEPs do estado {estado}: {e}")
        return None

def buscar_cep_por_cidade(estado, cidade):
    """Busca CEPs de uma cidade específica em um estado"""
    url = f"https://viacep.com.br/ws/{estado}/{cidade}/json/"
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Erro ao buscar CEPs da cidade {cidade} no estado {estado}: {e}")
        return None

def buscar_cep_por_logradouro(estado, cidade, logradouro):
    """Busca CEPs por logradouro específico"""
    url = f"https://viacep.com.br/ws/{estado}/{cidade}/{logradouro}/json/"
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Erro ao buscar CEP para {logradouro}, {cidade}/{estado}: {e}")
        return None

def buscar_cep_exato(cep):
    """Busca informações de um CEP específico"""
    url = f"https://viacep.com.br/ws/{cep}/json/"
    try:
        response = requests.get(url)
        response.raise_for_status()
        dados = response.json()
        if 'erro' in dados:
            print(f"CEP {cep} não encontrado.")
            return None
        return dados
    except requests.exceptions.RequestException as e:
        print(f"Erro ao buscar CEP {cep}: {e}")
        return None

def main():
    print("=== Consulta de CEP dos Estados Brasileiros ===")
    print("1. Buscar por CEP específico")
    print("2. Buscar por estado")
    print("3. Buscar por estado e cidade")
    print("4. Buscar por estado, cidade e logradouro")
    print("5. Sair")
    
    while True:
        opcao = input("\nEscolha uma opção (1-5): ").strip()
        
        if opcao == '1':
            cep = input("Digite o CEP (somente números): ").strip()
            resultado = buscar_cep_exato(cep)
            if resultado:
                print("\nResultado:")
                for chave, valor in resultado.items():
                    print(f"{chave.upper()}: {valor}")
                    
        elif opcao == '2':
            estado = input("Digite a sigla do estado (ex: SP, RJ): ").strip().upper()
            resultado = buscar_cep_por_estado(estado)
            if resultado:
                print(f"\nPrimeiros 5 CEPs encontrados para o estado {estado}:")
                for i, cep_info in enumerate(resultado[:5]):
                    print(f"{i+1}. {cep_info.get('cep', 'N/A')} - {cep_info.get('logradouro', 'N/A')}, {cep_info.get('bairro', 'N/A')}")
                if len(resultado) > 5:
                    print(f"... e mais {len(resultado) - 5} resultados.")
                    
        elif opcao == '3':
            estado = input("Digite a sigla do estado (ex: SP, RJ): ").strip().upper()
            cidade = input("Digite o nome da cidade: ").strip()
            resultado = buscar_cep_por_cidade(estado, cidade)
            if resultado:
                print(f"\nCEPs encontrados para {cidade}/{estado}:")
                for i, cep_info in enumerate(resultado[:10]):
                    print(f"{i+1}. {cep_info.get('cep', 'N/A')} - {cep_info.get('logradouro', 'N/A')}")
                if len(resultado) > 10:
                    print(f"... e mais {len(resultado) - 10} resultados.")
                    
        elif opcao == '4':
            estado = input("Digite a sigla do estado (ex: SP, RJ): ").strip().upper()
            cidade = input("Digite o nome da cidade: ").strip()
            logradouro = input("Digite o nome do logradouro: ").strip()
            resultado = buscar_cep_por_logradouro(estado, cidade, logradouro)
            if resultado:
                print(f"\nResultado para {logradouro}, {cidade}/{estado}:")
                for chave, valor in resultado.items():
                    print(f"{chave.upper()}: {valor}")
                    
        elif opcao == '5':
            print("Saindo...")
            break
            
        else:
            print("Opção inválida. Por favor, escolha entre 1 e 5.")

if __name__ == "__main__":
    main()