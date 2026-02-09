#!/usr/bin/env python
# coding: utf-8

# In[ ]:


def diz01(self):
    return 'Oi'
    
def somavalores():
    return 10 + 2


# In[3]:


def cantar(nome):
    return f'{nome}! Parabens for you'

cantar(input('Aniversariante: '))


# In[ ]:


def somavalores(num1, num2):
    return num1 + num2

somavalores(num1= 5, num2= 6)
somavalores(10,5)


# In[ ]:


def geradordedesconto(valor, desconto = 0.1, *args, **kwargs):
    return valor * desconto

geradordedesconto(100, 0.2)


# In[6]:


import time

print('Vascoooooo')
time.sleep(4)
print('Vascoooooo')


# In[5]:


from datetime import datetime
import locale



locale.setlocale(locale.LC_TIME, 'pt_BR.utf8')
locale.setlocale(locale.LC_TIME,'portuguese')


datetime.today()
hoje = datetime.now().strftime("%d/%m/%y | %H:%M")


# In[19]:


with open ("teste.txt", mode = 'a', encoding ="UTF8") as arquivo:
    arquivo.write("SaBOOOOR energetico\n Sabooor Milf".title())


# In[22]:


with open ("teste.txt", encoding ="UTF8") as arquivo:
    dados = arquivo.readlines()

dados

for linha in dados:
    print(linha.replace("\n",""))


# In[ ]:


import json
try:
    with open(r"C:\Projeto Hashtag\Aula 3\contas.json", 'r', encoding="UTF8") as arquivo:

        dados = json.load(arquivo)
except FileNotFoundError as e:
    print(e)
finally:
    print("aoba")



    


# In[4]:


dados


# In[7]:


from datetime import datetime


for dado in dados:
    dado['vencimento'] = datetime.strptime(dado['vencimento'],'%d/%m/%Y')


# In[9]:


dados[0]['vencimento']


# In[18]:


from datetime import datetime


hoje = datetime.today()
conta_vencidas = []


for dado in dados:
    if dado['vencimento'] < hoje and dado['status'] == "Em aberto" and dado['tipo'] == 'Pagar':
        conta_vencidas.append(dado)

len(conta_vencidas)


# In[23]:


total_quantidade = len(conta_vencidas)


total_financeiro = sum(dado['valor'] for dado in conta_vencidas)

print(f"Quantidade: {total_quantidade}")
print(f"Valor Total: R$ {total_financeiro:.2f}")


# In[22]:


total_vencimento = 0

for dado in conta_vencidas:
    total_vencimento == dado['valor']

round(total_vencimento, 2)


# In[ ]:


import json
from datetime import datetime

caminho_arquivo = r'C:\Projeto Hashtag\Aula 3\contas.json'

try:
    with open(caminho_arquivo, 'r', encoding='utf-8') as arquivo_contas:
        contas = json.load(arquivo_contas)

    hoje = datetime.now()
    total_pagar = 0.0
    total_receber = 0.0
    total_vencido = 0.0

    for conta in contas:
        dt_vencimento = datetime.strptime(conta['vencimento'], '%d/%m/%Y')
        valor = conta['valor']
        
        tipo = conta['tipo'].strip().title()
        status = conta['status'].lower()

        if tipo == 'Pagar':
            total_pagar += valor
        elif tipo == 'Receber':
            total_receber += valor

        if status == 'em aberto' and dt_vencimento < hoje:
            total_vencido += valor

    saldo_consolidado = total_receber - total_pagar

    print(f"Total a Pagar:   R$ {total_pagar:.2f}")
    print(f"Total a Receber: R$ {total_receber:.2f}")
    print(f"Total Vencido:   R$ {total_vencido:.2f}")
    print(f"Saldo Final:     R$ {saldo_consolidado:.2f}")

except FileNotFoundError:
    print("Errouuuu o arquivo")


# In[ ]:


import json
from datetime import datetime

caminho_arquivo = r'C:\Projeto Hashtag\Aula 3\contas.json'

try:
    with open(caminho_arquivo, 'r', encoding='utf-8') as arquivo_contas:
        contas = json.load(arquivo_contas)

        conta_vencidas =[]
        conta_vencidas_receber = []
        conta_vencidas_pagar = []

        for conta in contas:
            if conta['vencimento']< datetime.today():
                conta_vencidas.append(conta)
            elif conta['tipo'] == 'Pagar':
                conta_vencidas_pagar.append(conta)
            elif conta['tipo'] == 'Receber':
                conta_vencidas_receber.append(conta)



except FileNotFoundError:
    print("Errouuuu o arquivo")      


# In[ ]:




