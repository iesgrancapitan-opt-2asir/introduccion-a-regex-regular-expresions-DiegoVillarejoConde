[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/jSI4JbyC)
# Introducción a las Expresiones Regulares en Python

Las expresiones regulares (regex) son patrones de búsqueda que permiten encontrar, validar y manipular texto de forma flexible y potente.

Importar el módulo

```python
import re
```


## Funciones principales
### re.search() — Buscar la primera coincidencia

Devuelve un objeto Match si encuentra el patrón, o None si no.

```python
texto = "Mi correo es usuario@ejemplo.com"
resultado = re.search(r'\w+@\w+\.\w+', texto)

if resultado:
    print(resultado.group())  # usuario@ejemplo.com
```

### re.match() — Buscar solo al inicio

Solo coincide si el patrón está al principio del string.

```python
texto = "Python es genial"
resultado = re.match(r'Python', texto)

if resultado:
    print("Empieza con Python")
```

### re.findall() — Todas las coincidencias

Devuelve una lista con todas las coincidencias.

```python
texto = "Hay 3 gatos, 5 perros y 12 pájaros"
numeros = re.findall(r'\d+', texto)

print(numeros)  # ['3', '5', '12']
```

### re.sub() — Reemplazar

Sustituye las coincidencias por otro texto.

```python
texto = "Hola mundo mundo"
nuevo = re.sub(r'mundo', 'Python', texto)

print(nuevo)  # Hola Python Python
```

### re.split() — Dividir por patrón

Divide el string usando el patrón como separador.

```python
texto = "manzana;pera,naranja plátano"
frutas = re.split(r'[;,\s]+', texto)

print(frutas)  # ['manzana', 'pera', 'naranja', 'plátano']
```

### Metacaracteres básicos

| Símbolo | Significado | Ejemplo |
|---------|-------------|---------|
| . | Cualquier carácter (excepto salto de línea) | a.c → "abc", "a1c" |
| \d | Dígito (0-9) | \d{3} → "123" |
| \D | No dígito | \D+ → "abc" |
| \w | Alfanumérico (letras, dígitos, ) | \w+ → "hola1" |
| \W | No alfanumérico | \W → "@", " " |
| \s | Espacio en blanco | \s+ → "   " |
| \S | No espacio | \S+ → "texto" |
| ^ | Inicio del string | ^Hola |
| $ | Fin del string | fin$ |

### Cuantificadores

| Símbolo | Significado |
|---------|-------------|
| * | 0 o más veces |
| + | 1 o más veces |
| ? | 0 o 1 vez (opcional) |
| {n} | Exactamente n veces |
| {n,m} | Entre n y m veces |

```python
# Ejemplo: encontrar palabras de 4+ letras
texto = "El sol brilla en el cielo azul"
palabras = re.findall(r'\b\w{4,}\b', texto) # \b boundary, ni números, ni letras ni "_"

print(palabras)  # ['brilla', 'cielo', 'azul']
```

## Grupos y alternancia
### Grupos con paréntesis

```python
texto = "Fecha: 2024-01-15"
resultado = re.search(r'(\d{4})-(\d{2})-(\d{2})', texto)

if resultado:
    print(f"Año: {resultado.group(1)}")   # 2024
    print(f"Mes: {resultado.group(2)}")   # 01
    print(f"Día: {resultado.group(3)}")   # 15
```

### Alternancia con |

```python
texto = "Tengo un perro y un gato"
mascotas = re.findall(r'perro|gato', texto)

print(mascotas)  # ['perro', 'gato']
```

## Clases de caracteres []

```python
# Vocales
vocales = re.findall(r'[aeiou]', "Hola Mundo")
print(vocales)  # ['o', 'a', 'u', 'o']

# Rango de letras
mayusculas = re.findall(r'[A-Z]', "Hola Mundo")
print(mayusculas)  # ['H', 'M']

# Negación: todo excepto dígitos
nodigitos = re.findall(r'[^0-9]+', "abc123def")
print(nodigitos)  # ['abc', 'def']
```

## Flags útiles

```python
# re.IGNORECASE (re.I) — Ignorar mayúsculas/minúsculas
resultado = re.findall(r'python', "Python PYTHON python", re.I)
print(resultado)  # ['Python', 'PYTHON', 'python']

# re.MULTILINE (re.M) — ^ y $ funcionan por línea
texto = "línea1\nlínea2\nlínea3"
inicios = re.findall(r'^\w+', texto, re.M)
print(inicios)  # ['línea1', 'línea2', 'línea3']
```

# Ejercicios

## Patrones sencillos
1. Escribe un patrón que encuentre todas las palabras que empiecen por mayúscula en un texto.
   ![Resultado:](ejercicio1.png)
2. Crea un patrón que detecte números de teléfono con formato XXX-XXX-XXX (9 dígitos separados por guiones).
   ![Resultado:](ejercicio2.png)
3. Encuentra todas las palabras de exactamente 5 letras en una frase.
   ![Resultado:](ejercicio3.png)
4. Extrae todos los hashtags de un texto (palabras que empiecen por #).
   ![Resultado:](ejercicio4.png)
5. Busca todas las ocurrencias de "si" o "no" (ignorando mayúsculas).
   ![Resultado:](ejercicio5.png)


## Patrones intermedios
6. Valida si un string es un código postal español válido (5 dígitos, el primero no puede ser 0).
   ![Resultado:](ejercicio6.png)
7. Extrae el usuario y dominio de una dirección de correo electrónico usando grupos.
   ![Resultado:](ejercicio7.png)
8. Encuentra todas las direcciones IP en un texto (formato simplificado: XXX.XXX.XXX.XXX).
   ![Resultado:](ejercicio8.png)
9.  Crea un patrón que detecte matrículas españolas nuevas (4 dígitos + 3 letras consonantes).
    ![Resultado:](ejercicio9.png)
10. Extrae todas las URLs que comiencen por http:// o https://.
    ![Resultado:](ejercicio10.png)

## Patrones complejos
11. Valida contraseñas que cumplan: mínimo 8 caracteres, al menos una mayúscula, una minúscula y un dígito.
    ![Resultado:](ejercicio11.png)
12. Extrae fechas en formato DD/MM/AAAA o DD-MM-AAAA y separa día, mes y año en grupos.
    ![Resultado:](ejercicio12.png)

## Ejercicios con funciones
13. Usa re.sub() para censurar palabras malsonantes en un texto, reemplazándolas por asteriscos.
    ![Resultado:](ejercicio13.png)
14. Usa re.split() para dividir un texto en oraciones (separar por ., ! o ?).
    ![Resultado:](ejercicio14.png)
15. Escribe una función que use re.findall() para contar cuántas veces aparece cada vocal en un texto.
    
16. Crea una función que use re.sub() para convertir fechas de formato AAAA-MM-DD a DD/MM/AAAA.
    ![Resultado:](ejercicio16.png)
17. Escribe una función que valide una lista de emails y devuelva solo los válidos usando re.match()`.
    ![Resultado:](ejercicio17.png)

# Recursos adicionales
• Documentación oficial: https://docs.python.org/3/library/re.html
• Probador online: https://regex101.com (selecciona Python)

Ejercicios resueltos: ![Resolución](ejercicios_regex_resueltos.py)