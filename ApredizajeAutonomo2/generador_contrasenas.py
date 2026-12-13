import secrets
import string
import subprocess

def evaluar_fortaleza(longitud, mayus, numeros, simbolos):
    tipos = sum([True, mayus, numeros, simbolos])
    if longitud >= 12 and tipos >= 3:
        return "ALTA (Muy segura)"
    elif longitud >= 8 and tipos >= 2:
        return "MEDIA (Aceptable)"
    return "BAJA (Se recomienda combinar mas caracteres)"

def copiar_portapapeles(texto):
    try:
        subprocess.run(['clip'], input=texto.strip().encode('utf-16'), check=True)
        return True
    except Exception:
        return False

def generar_contrasena(longitud, usar_mayus, usar_numeros, usar_simbolos):
    caracteres = string.ascii_lowercase
    if usar_mayus:
        caracteres += string.ascii_uppercase
    if usar_numeros:
        caracteres += string.digits
    if usar_simbolos:
        caracteres += string.punctuation

    contrasena = ""
    for _ in range(longitud):
        contrasena += secrets.choice(caracteres)
    return contrasena

def main():
    print("--- GENERADOR SEGURO DE CONTRASENAS ---")
    while True:
        try:
            longitud = int(input("\nLongitud de la contrasena (minimo 8): "))
            if longitud < 8:
                print("Error: Debe tener al menos 8 caracteres.")
                continue
                
            mayus = input("Incluir mayusculas? (s/n): ").lower() == 's'
            numeros = input("Incluir numeros? (s/n): ").lower() == 's'
            simbolos = input("Incluir simbolos? (s/n): ").lower() == 's'
            
            resultado = generar_contrasena(longitud, mayus, numeros, simbolos)
            nivel = evaluar_fortaleza(longitud, mayus, numeros, simbolos)
            
            print(f"\nContrasena generada: {resultado}")
            print(f"Nivel de seguridad: {nivel}")
            
            if copiar_portapapeles(resultado):
                print("(Copiada automaticamente al portapapeles)")
                
        except ValueError:
            print("Error: Ingresa solo numeros.")
            continue

        if input("\nGenerar otra? (s/n): ").lower() != 's':
            print("Programa finalizado.")
            break

if __name__ == "__main__":
    main()
