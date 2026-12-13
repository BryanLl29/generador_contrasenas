import secrets
import string
import tkinter as tk

def evaluar_fortaleza(longitud, mayus, numeros, simbolos):
    # Calculamos cuantos tipos de caracteres diferentes se incluyeron
    tipos = sum([True, mayus, numeros, simbolos])
    
    # Condicionales para determinar el nivel de seguridad / entropia
    if longitud >= 12 and tipos >= 3:
        return "ALTA (Muy segura)"
    elif longitud >= 8 and tipos >= 2:
        return "MEDIA (Aceptable)"
    return "BAJA (Se recomienda combinar mas caracteres)"

def copiar_portapapeles(texto):
    # Conectamos con el portapapeles del sistema operativo usando tkinter
    try:
        r = tk.Tk()
        r.withdraw()
        r.clipboard_clear()
        r.clipboard_append(texto)
        r.update()
        r.destroy()
        return True
    except Exception:
        return False

def generar_contrasena(longitud, usar_mayus, usar_numeros, usar_simbolos):
    # Base de caracteres en minusculas
    caracteres = string.ascii_lowercase
    
    # Condicionales para agregar mayusculas, numeros y simbolos
    if usar_mayus:
        caracteres += string.ascii_uppercase
    if usar_numeros:
        caracteres += string.digits
    if usar_simbolos:
        caracteres += string.punctuation

    contrasena = ""
    # Bucle para construir la clave de forma criptograficamente segura
    for _ in range(longitud):
        contrasena += secrets.choice(caracteres)
        
    return contrasena

def main():
    print("--- GENERADOR SEGURO DE CONTRASENAS ---")
    
    # Bucle principal para permitir generar multiples claves
    while True:
        try:
            longitud = int(input("\nLongitud de la contrasena (minimo 8): "))
            
            # Validacion de longitud minima por seguridad
            if longitud < 8:
                print("Error: Debe tener al menos 8 caracteres.")
                continue
                
            mayus = input("Incluir mayusculas? (s/n): ").lower() == 's'
            numeros = input("Incluir numeros? (s/n): ").lower() == 's'
            simbolos = input("Incluir simbolos? (s/n): ").lower() == 's'
            
            # Llamamos al motor generador y al evaluador de fortaleza
            resultado = generar_contrasena(longitud, mayus, numeros, simbolos)
            nivel = evaluar_fortaleza(longitud, mayus, numeros, simbolos)
            
            print(f"\nContrasena generada: {resultado}")
            print(f"Nivel de seguridad: {nivel}")
            
            # Copiamos al portapapeles automaticamente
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
