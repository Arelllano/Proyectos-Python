# Calculadora basica
print('CALCULADORA')

# Solictud de numeros iniciales
num1 = round(float(input('Dame un numero: ')),2)
num2 = round(float(input('Dame un numero: ')),2)
result = None

# Solicitud de la operacion 
operacion = input('Dime la operacion que realizaras: +, -, *, / ').strip()

# Concicionales 
if operacion == '+':
    result = num1 + num2
elif operacion == '-':
    result = num1 - num2
elif operacion == '*':
    result = num1 * num2
elif operacion  == '/':
    if num2 ==0:
        print('No es posible dividir entre cero')
    else:
        result = num1 / num2    
else:
    print('No es un parametro valido')

if result is not None:   
    round(result,2) 
    print(num1)
    print(num2)
    print(f'El resultado a la operacion es: {result}')

