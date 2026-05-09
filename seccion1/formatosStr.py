name = 'Andres'
age = 40
text = f"Me llamo {name} y tengo {age}"
print(text)

a = 5
b = 3 
print(f"la suma de {a} y {b} es { a + b }")

result = f"el precio es {a * b } dolares"
print(result)

price = 50
txt = f"este producto es muy { "caro" if price > 50 else "barato" }"
print(txt)

frutas = 'manzanas'
txt = f"me encantan las {frutas.upper()}"
print(txt)

price = 59
txt = f"el precio es {price} dolares"
print(txt.format(price = 49 ))

txt = f"Oferta por solo {price:,20} dolares"
print(txt.format(price = 40))