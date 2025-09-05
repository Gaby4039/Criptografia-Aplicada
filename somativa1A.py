import comparaRC4AES as AES #Entregar / Para cada resultado, colocar os prints
import os
from base64 import b64encode

'''
EXERCICIO: 

Faça as chamadas para criptografar e descriptografar com AES em cada um dos 4 modos: ECB, CBC, CTR e GCM 
O modo ECB foi fornecido como exemplo. Inclua o teste para os outros 3 modos CBC, CTR e GCM 
plaintext = 'TESTE DA EQUIPE X' ou 'TESTE DO ESTUDANTE XX' 

PARA ENTREGAR A ATIVIDADE COPIE O RESULTADO DO PRINT NO FINAL DO ARQUIVO

'''
    
msg = 'Gabrielly'    
plaintext = msg.encode('UTF-8')

if len(plaintext) % 16 != 0: 
    plaintext = plaintext + bytearray(16 - len(msg)%16)
    
chave = os.urandom(16)


# Copie e modifique esta seção para os 3 modos restantes
#-----------------------------------------------------
modo = 'ECB' #Trocar os modos
print(f'\nTESTE DO MODO {modo}')
print( 'chave:', [ b for b in chave ] )
try:
    ciphertext, iv, tag = AES.cifra_AES(plaintext, chave, modo)

    if iv is not None: print( 'iv:', [ b for b in iv ] )
    if tag is not None: print( 'tag:', [ b for b in tag ] )
    print('Ciphertext (B64):', b64encode(ciphertext))

    plaintext = AES.decifra_AES(ciphertext, chave, modo) #Muda para cada modo
    print('Plaintext:', plaintext.decode())

except Exception as e:    
    print(e)
#-----------------------------------------------------
modo = 'CBC' #Trocar os modos
print(f'\nTESTE DO MODO {modo}')
print( 'chave:', [ b for b in chave ] )
try:
    ciphertext, iv, tag = AES.cifra_AES(plaintext, chave, modo)

    if iv is not None: print( 'iv:', [ b for b in iv ] )
    if tag is not None: print( 'tag:', [ b for b in tag ] )
    print('Ciphertext (B64):', b64encode(ciphertext))

    plaintext = AES.decifra_AES(ciphertext, chave, modo, iv) #Muda para cada modo
    print('Plaintext:', plaintext.decode())

except Exception as e:    
    print(e)

#-----------------------------------------------------
modo = 'CTR' #Trocar os modos
print(f'\nTESTE DO MODO {modo}')
print( 'chave:', [ b for b in chave ] )
try:
    ciphertext, iv, tag = AES.cifra_AES(plaintext, chave, modo)

    if iv is not None: print( 'iv:', [ b for b in iv ] )
    if tag is not None: print( 'tag:', [ b for b in tag ] )
    print('Ciphertext (B64):', b64encode(ciphertext))

    plaintext = AES.decifra_AES(ciphertext, chave, modo, iv) #Muda para cada modo
    print('Plaintext:', plaintext.decode())

except Exception as e:    
    print(e)

    #-----------------------------------------------------
modo = 'GCM' #Trocar os modos
print(f'\nTESTE DO MODO {modo}')
print( 'chave:', [ b for b in chave ] )
try:
    ciphertext, iv, tag = AES.cifra_AES(plaintext, chave, modo)

    if iv is not None: print( 'iv:', [ b for b in iv ] )
    if tag is not None: print( 'tag:', [ b for b in tag ] )
    print('Ciphertext (B64):', b64encode(ciphertext))

    plaintext = AES.decifra_AES(ciphertext, chave, modo, iv, tag) #Muda para cada modo
    print('Plaintext:', plaintext.decode())

except Exception as e:    
    print(e)

'''
--------------------------------------------------------------------------------------------------------
COLOQUE O PRINT COM OS RESULTADOS AQUI

TESTE DO MODO ECB
chave: [206, 108, 160, 60, 224, 51, 215, 191, 115, 28, 148, 197, 62, 249, 92, 85]
O modo ECB critografa cada bloco separadamente
Ciphertext (B64): b'El34zEC+dmKvjc5UTtg5/g=='
Plaintext: Gabrielly

TESTE DO MODO CBC
chave: [206, 108, 160, 60, 224, 51, 215, 191, 115, 28, 148, 197, 62, 249, 92, 85]
O modo CBC faz um XOR de cada bloco com o anterior e cria um problema de paralelismo
iv: [149, 40, 102, 40, 183, 84, 67, 239, 83, 11, 183, 183, 93, 86, 209, 145]
Ciphertext (B64): b'q3wW0nxlrZWdl5axhpZCow=='
Plaintext: Gabrielly

TESTE DO MODO CTR
chave: [206, 108, 160, 60, 224, 51, 215, 191, 115, 28, 148, 197, 62, 249, 92, 85]
O modo CTR usa o AES para gerar um keystream para um XOR cipher
iv: [116, 126, 251, 84, 152, 100, 176, 123, 249, 185, 37, 115, 190, 123, 22, 249]
Ciphertext (B64): b'zMOARcsLRCnTdCV+J1/0RQ=='
Plaintext: Gabrielly

TESTE DO MODO GCM
chave: [206, 108, 160, 60, 224, 51, 215, 191, 115, 28, 148, 197, 62, 249, 92, 85]
O modo GCM é similar ao CTC mais adiciona um tag de autenticacao
iv: [91, 59, 60, 254, 188, 223, 43, 201, 53, 242, 93, 228, 226, 22, 31, 171]
tag: [206, 82, 129, 147, 39, 226, 242, 134, 177, 140, 108, 16, 35, 199, 194, 175]
Ciphertext (B64): b'aOU5RobLKtak1GbqfuGurQ=='
Plaintext: Gabrielly


'''
