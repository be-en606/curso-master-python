text = 'Andres Guzman'


print(text[0:6:2]) # imprime solo el caracter que este en la posicion seleccionada
print(text[7:]) # imprime APARTIR del posicion seleccionada
print(text[:6]) # imprime HASTA la posicion seleccionada
print(text[: :]) # imprime todo
print(text[: :-1]) # imprime todo en reversa


texto = 'Python'
print(texto[0:4]) # pyth
print(texto[:4]) # Py
print(texto[2:]) # thon
print(texto[::2]) # imprime cada 2 caracteres ( Pto)

text = "Hola mundo"
new_text = text[:5] + text[5:].replace('mundo','python')
print(new_text)

tex = "Python es genial"
parts = text.split() # lo transforma en lista
parts2 = parts[:2]
parts_reverse = parts[::-1]
text_reverse = ' '.join(parts_reverse)

text = 'Python'
print(text[:2].lowe() + text[2:].upper())


text = '   hola Python'
print(text.string()[:5])
print(text.strip[5:])