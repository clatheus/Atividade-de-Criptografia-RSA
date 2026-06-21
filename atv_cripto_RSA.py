ciphertext = [
    2063, 4589, 3768, 4028, 2787, 660, 2063, 2063, 1571, 2640, 
    3034, 4620, 3296, 3957, 732, 4467, 4188, 572, 673, 472, 3798
]
D = 2089
n = 4757

tabela_conversao = {
    11: 'A', 12: 'B', 13: 'C', 14: 'D', 15: 'E', 16: 'F', 17: 'G', 18: 'H', 19: 'I',
    21: 'J', 22: 'K', 23: 'L', 24: 'M', 25: 'N', 26: 'O', 27: 'P', 28: 'Q', 29: 'R',
    31: 'S', 32: 'T', 33: 'U', 34: 'V', 35: 'W', 36: 'X', 37: 'Y', 38: 'Z',
    39: ' ', 41: '.', 42: ',', 43: '!', 44: '?'
}

blocos_decifrados = [pow(c, D, n) for c in ciphertext]

cadeia_digitos = ""
for bloco in blocos_decifrados[:-1]:
    cadeia_digitos += f"{bloco:03d}"
cadeia_digitos += f"{blocos_decifrados[-1]:02d}"

mensagem_final = ""
for i in range(0, len(cadeia_digitos), 2):
    par_digitos = int(cadeia_digitos[i:i+2])
    mensagem_final += tabela_conversao.get(par_digitos, '[?]')

print("--- Mensagem Codificada ---")
print("2063-4589-3768-4028-2787-660-2063-2063-1571-2640-3034-4620-3296-3957-732-4467-4188-572-673-472-3798\n")
print("--- Chaves privadas ---")
print("D = 2089")
print("n = 4757\n")
print("--- Resultados ---")
print(f"Valores numéricos decifrados por bloco: {blocos_decifrados}\n")
print(f"Mensagem decodificada: {mensagem_final}")