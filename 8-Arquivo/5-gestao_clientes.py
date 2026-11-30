from dataclasses import dataclass
import os
os.system('cls')

ARQUIVO = 'gestao_clientes.csv'

@dataclass
class Cliente:
    nome: str
    email: str
    telefone: str
    
def 