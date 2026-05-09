name = 'Andres Guzman'
course = 'Curso de Python'
name_upper = name.upper()
course_lower = course.lower()

print(name.upper) # ".upper" hace que todo se imprima en mayus
print(course.lower()) # ".lower" hace que todo se imprima en minuscula

words = 'curso de python'
print(words.capitalize()) # la primera letra en mayuscula
print(words.title()) # la primera letra DE CADA PALABRA en mayuscula

words = '     hola Andres '
print(words.strip()) # elimina espacios al principio y al final
print(words.lstrip()) # elimina espacios al principio
print(words.rstrip) # elimina espacios al final

text = 'Hola Java'
print(text.replace('java', 'python'))

text = 'Andres,Guzman,Python,Angular'
data_list = text.split(",")
print(data_list[2]) # imprime el elemento en la posicion 2

data = ['Andres2','Guzman2','Python2','java2','Angular2']
text = " ".join(data)
print(text)

text = "Hola, Andres como estas?"
print(text.find('Andres'))
print(text.index('como'))

print(text.startswith('Hola,')) # analiza como empieza el texto
print(text.endswith('?')) # analiza como termina

number = '1234' 
decimal = '1234.45'
text = "python"
mix = "python3"

print(number.isnumeric()) # veridifica si es numerico
print(number.isdecimal()) # verifica si es un decimal
print(mix.isalnum()) # verifica si tiene mixto
print(mix.isalpha()) # verifica si es alfabetico
print(text.isalpha())

text = "   hola Andres como estas, bienvenido al curso de python   "
text_clean = text.strip().capitalize().title()
print(text_clean)

new_text = text_clean.replace('Curso De Python', 'Curso de Python 3')
print(new_text)

words = new_text.split()
print(words)


# anotacion: Aunque .isdecimal(), .isdigit() e .isnumeric()
#  parecen similares,
#  tienen diferencias clave en qué consideran como “número”.
# .isdecimal() = no acepta numeros en fracciones / no acepta subindices y superindices
#  .isdigit() = no acepta fracciones / si acepta subindices y superindices
#  .isnumeric() = si acepta fracciones / si acepta subindices y superindices