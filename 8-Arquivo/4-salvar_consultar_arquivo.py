from dataclasses import dataclass
import os
os.system('cls')

@dataclass
class Clientes:
    nome: str
    idade: int
    altura: float

ARQUIVO = 'dados_clientes.csv'
QUANTIDADE_CLIENTES = 2
lista_clientes = []

def salvar_cliente(lista_clientes):
    # Salvando em um arquivo.
    with open(ARQUIVO, 'a') as arquivo_clientes:
        for cliente in lista_clientes:
            arquivo_clientes.write(f'{cliente.nome}, {cliente.idade}, {cliente.altura}\n')
    print('Cliente salvo com sucesso! \n')

def ler_dados_clientes():
    # Lendo um arquivo.
    lista_clientes.clear()
    with open(ARQUIVO, 'r') as arquivo_clientes:
        for linha in arquivo_clientes:
            nome, idade, altura = linha.strip().split(',')
            lista_clientes.append(Clientes(
                nome=nome, idade=int(idade), altura=float(altura)
            ))

    print('\nExibindo dados dos clientes: ')
    for cliente in lista_clientes:
        print(f'Nome: {cliente.nome}')
        print(f'Idade: {cliente.idade}')
        print(f'Altura: {cliente.altura}')
        print('==========================')

novo_cliente = Clientes(
    nome= input('Digite seu nome: '),
    idade= int(input('Digite sua idade: ')),
    altura=float(input('Digite sua altura: '))
)
lista_clientes.append(novo_cliente)

salvar_cliente(lista_clientes)
ler_dados_clientes()