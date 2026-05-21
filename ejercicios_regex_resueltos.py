#Autor: Diego Villarejo Conde

import re

# 1. Palabras que empiecen por mayúscula
texto = "Hola soy Diego y vivo en Madrid"
print("Ejercicio 1")
print(re.findall(r'\b[A-Z][a-z]+\b', texto))

# 2. Teléfonos con formato XXX-XXX-XXX
texto = "Mi numero es 600-123-456"
print("\nEjercicio 2")
print(re.findall(r'\d{3}-\d{3}-\d{3}', texto))

# 3. Palabras de exactamente 5 letras
texto = "Tengo cinco perros en casa"
print("\nEjercicio 3")
print(re.findall(r'\b[a-zA-Z]{5}\b', texto))

# 4. Hashtags
texto = "Estoy aprendiendo #Python y #regex"
print("\nEjercicio 4")
print(re.findall(r'#\w+', texto))

# 5. Buscar si o no ignorando mayúsculas
texto = "Si quieres digo no, SI o NO"
print("\nEjercicio 5")
print(re.findall(r'\bsi\b|\bno\b', texto, re.IGNORECASE))

# 6. Código postal español válido
codigo_postal = "28013"
print("\nEjercicio 6")
print(bool(re.match(r'^[1-9]\d{4}$', codigo_postal)))

# 7. Sacar usuario y dominio de un email
email = "usuario@gmail.com"
print("\nEjercicio 7")
resultado = re.match(r'(\w+)@(\w+\.\w+)', email)
if resultado:
    print("Usuario:", resultado.group(1))
    print("Dominio:", resultado.group(2))

# 8. Direcciones IP
texto = "Mi IP es 192.168.1.1"
print("\nEjercicio 8")
print(re.findall(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', texto))

# 9. Matrículas españolas nuevas
texto = "Mi coche tiene la matricula 1234BCD"
print("\nEjercicio 9")
print(re.findall(r'\d{4}[BCDFGHJKLMNPRSTVWXYZ]{3}', texto))

# 10. URLs que empiezan por http o https
texto = "Web: https://google.com y http://ejemplo.com"
print("\nEjercicio 10")
print(re.findall(r'https?://\S+', texto))

# 11. Validar contraseña
password = "Hola1234"
print("\nEjercicio 11")
patron = r'^(?=.*[A-Z])(?=.*[a-z])(?=.*\d).{8,}$'
print(bool(re.match(patron, password)))

# 12. Fechas DD/MM/AAAA o DD-MM-AAAA
texto = "Fechas: 20/05/2026 y 21-05-2026"
print("\nEjercicio 12")
print(re.findall(r'(\d{2})[/-](\d{2})[/-](\d{4})', texto))

# 13. Censurar palabras malsonantes
texto = "Eres tonto y malo"
print("\nEjercicio 13")
print(re.sub(r'tonto|malo', '****', texto, flags=re.IGNORECASE))

# 14. Dividir texto en oraciones
texto = "Hola. Que tal? Muy bien!"
print("\nEjercicio 14")
print(re.split(r'[.!?]', texto))

# 16. Cambiar fecha AAAA-MM-DD a DD/MM/AAAA
texto = "La fecha es 2026-05-20"
print("\nEjercicio 16")
print(re.sub(r'(\d{4})-(\d{2})-(\d{2})', r'\3/\2/\1', texto))

# 17. Validar lista de emails
emails = ["uno@gmail.com", "correo_mal", "dos@hotmail.com"]
validos = []

for email in emails:
    if re.match(r'\w+@\w+\.\w+', email):
        validos.append(email)

print("\nEjercicio 17")
print(validos)
