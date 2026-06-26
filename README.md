# Consulta de CEP dos Estados Brasileiros

Esta é uma aplicação simples em Python para consultar CEPs (Códigos de Endereçamento Postal) dos estados brasileiros utilizando a API pública do ViaCEP.

## Funcionalidades

- Buscar informações detalhadas de um CEP específico
- Listar CEPs por estado
- Buscar CEPs por estado e cidade
- Buscar CEPs por estado, cidade e logradouro

## Como usar

1. Certifique-se de ter o Python 3.6+ instalado
2. Instale as dependências:
   ```
   pip install -r requirements.txt
   ```
3. Execute a aplicação:
   ```
   python cep_lookup.py
   ```

## Dependências

- requests: Biblioteca para fazer requisições HTTP

## API utilizada

Esta aplicação utiliza a API pública do ViaCEP (https://viacep.com.br/), que oferece consulta gratuita de CEPs brasileiros.

## Exemplo de uso

Ao executar a aplicação, você verá um menu com as seguintes opções:
1. Buscar por CEP específico
2. Buscar por estado
3. Buscar por estado e cidade
4. Buscar por estado, cidade e logradouro
5. Sair

Basta seguir as instruções na tela para realizar suas consultas.
