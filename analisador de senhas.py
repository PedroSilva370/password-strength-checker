# ENTRADA
# mande a senha
senha = str(input('Envie sua senha para analise: '))

# PROCESSAMENTO
# analisar a senha e ver o tamanho, se tem letra maiuscula, minuscula, se tem numero, tem letras especiais
tamanho = len(senha)
tem_maiuscula = any(c.isupper() for c in senha)
tem_minuscula = any(c.islower() for c in senha)
tem_numero = any(c.isdigit() for c in senha)
tem_especial = any(not c.isalnum() for c in senha)

# e dar um nivel de para a senha dependendo da analise
forca = "Indefinida"
#fraca---------------------------------------------------------------------------------------------------------------------
if tamanho < 6:
    forca = "Fraca"
elif tamanho >= 6 and tem_maiuscula == False and tem_minuscula == True and tem_numero == False and tem_especial == False:
    forca = "Fraca"

#media---------------------------------------------------------------------------------------------------------------------
elif 9 >= tamanho >= 6 and tem_minuscula and tem_numero == True:
     forca = "Media"
elif 9 >= tamanho >= 6 and tem_maiuscula and tem_minuscula and tem_numero == True and tem_especial == False:
    forca = 'Media'

#forte---------------------------------------------------------------------------------------------------------------------
elif tamanho >= 10 and tem_maiuscula and tem_minuscula and tem_numero and tem_especial == True:
    forca = "Forte"
else:
    forca = "Fraca"

# SAÍDA
# retorno do processamento
resultado = {
    "tamanho": tamanho,
    "tem_maiuscula": tem_maiuscula,
    "tem_minuscula": tem_minuscula,
    "tem_numero": tem_numero,
    "tem_especial": tem_especial,
    "forca": forca
}

print(resultado)
