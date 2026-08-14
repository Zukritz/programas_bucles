#calculadora basica
while True:
    print("1.Suma 2.Resta 3.Multiplicacion 4.Division 5.Salir")
    op = (input("Opcion: "))
    if op == "5":
        break
    a = float(input("Ingrese el primer numero: "))
    b = float(input("Ingrese el segundo numero: "))
    match op:
        case "1": print(a + b)
        case "2": print(a - b)
        case "3": print(a * b)
        case "4":
            if b != 0:
                print(a/b)
            else:
                print("Error: Division por cero")
    respuesta = input("Desea realizar otra operacion? (s/n): ").lower()
    if respuesta == "n":
        break