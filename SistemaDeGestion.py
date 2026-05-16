import random

ROLES = ("admin", "usuario")
usuarios = []
GENERADOR_ID = 1

def validaStringVacio(campo):
    band = True
    valor = ""
    while band:
        valor = input(f"Ingrese el {campo}: ")
        if valor == "":
            print(f"Error, el {campo} no puede estar vacio")
        else:
            band = False
    return valor

def generarUsuario(nombre, apellido):
    return f"{nombre.strip().lower()}.{apellido.strip().lower()}"

def buscarPorId(idBuscado):
    for u in usuarios:
        if u["id"] == idBuscado:
            return u
    return None

def crearUsuario():
    global GENERADOR_ID
    print("\n--- CREANDO NUEVO USUARIO ---")

    nombre = validaStringVacio("nombre")
    apellido = validaStringVacio("apellido")
    username = generarUsuario(nombre, apellido)

    # chequea duplicados
    for u in usuarios:
        if u["usuario"] == username:
            print(f"Error: el usuario '{username}' ya existe")
            return

    # validacion edad
    band = True
    while band:
        try:
            edad = int(input("Ingrese edad: "))
            if edad < 18 or edad > 100:
                print("Error: la edad tiene que estar entre 18 y 100")
            else:
                band = False
        except ValueError:
            print("Error, ingrese un numero entero")

    # validacion rol
    band=True
    while band:
        rol=input(f"Ingrese rol {ROLES}: ").strip().lower()
        if rol not in ROLES:
            print("Error: el rol tiene que ser 'admin' o 'usuario'")
        else:
            band=False

    nuevoUsuario = {
        "id": GENERADOR_ID,
        "nombre": nombre,
        "apellido": apellido,
        "usuario": username,
        "edad": edad,
        "rol": rol
    }
    usuarios.append(nuevoUsuario)
    GENERADOR_ID+=1
    print(f"Usuario '{username}' creado con ID {nuevoUsuario['id']}")

def listarUsuarios():
    print("\n--- LISTA DE USUARIOS ---")
    if len(usuarios)==0:
        print("Error, no hay usuarios cargados")
        return

    for u in usuarios:
        print(f"ID: {u['id']} | Usuario: {u['usuario']} | Rol: {u['rol']} | Nombre: {u['nombre']} {u['apellido']} | Edad: {u['edad']}")

def buscarUsuario():
    print("\n--- BUSCAR USUARIO ---")
    user = input("Ingrese el username o ID a buscar: ").strip()
    encontrado = False
    for u in usuarios:
        if str(u["id"]) == user or u["usuario"] == user:
            print(f"\nUsuario encontrado:")
            print(f"ID: {u['id']}")
            print(f"Nombre: {u['nombre']} {u['apellido']}")
            print(f"Usuario: {u['usuario']}")
            print(f"Edad: {u['edad']}")
            print(f"Rol: {u['rol']}")
            encontrado = True
            break

    if not encontrado:
        print("No se encontro el usuario")

def editarUsuario():
    print("\n--- EDITAR USUARIO ---")
    try:
        idEditar = int(input("Ingrese el ID del usuario a editar: "))
    except ValueError:
        print("Error: el ID tiene que ser un numero")
        return
    usuarioActual = buscarPorId(idEditar)
    if usuarioActual == None:
        print("Error, usuario no encontrado")
        return
    print(f"Editando: {usuarioActual['usuario']} (presione enter para dejar igual)")

    nuevoNombre = input(f"Nuevo nombre [{usuarioActual['nombre']}]: ").strip()
    if nuevoNombre != "":
        usuarioActual['nombre'] = nuevoNombre

    nuevoApellido = input(f"Nuevo apellido [{usuarioActual['apellido']}]: ").strip()
    if nuevoApellido != "":
        usuarioActual['apellido'] = nuevoApellido

    # actualizacion del usuario
    if nuevoNombre != "" or nuevoApellido != "":
        nuevoUsername = generarUsuario(usuarioActual['nombre'], usuarioActual['apellido'])
        duplicado = False
        for u in usuarios:
            if u["usuario"] == nuevoUsername and u["id"] != idEditar:
                duplicado = True
                break
        if not duplicado:
            usuarioActual['usuario'] = nuevoUsername
        else:
            print(f"Aviso: '{nuevoUsername}' ya esta en uso, no se cambio el username")

    nuevaEdad = input(f"Nueva edad [{usuarioActual['edad']}]: ").strip()
    if nuevaEdad != "":
        try:
            edadInt = int(nuevaEdad)
            if 18 <= edadInt <= 100:
                usuarioActual['edad'] = edadInt
            else:
                print("Edad fuera de rango, se dejo la anterior")
        except ValueError:
            print("Valor invalido, se dejo la edad anterior")

    nuevoRol = input(f"Nuevo rol {ROLES} [{usuarioActual['rol']}]: ").strip().lower()
    if nuevoRol != "":
        if nuevoRol in ROLES:
            usuarioActual['rol'] = nuevoRol
        else:
            print("Rol invalido, se dejo el anterior")

    print("Usuario actualizado con exito")

def eliminarUsuario():
    print("\n--- ELIMINAR USUARIO ---")
    try:
        idEliminar = int(input("Ingrese el ID del usuario a eliminar: "))
    except ValueError:
        print("Error: el ID tiene que ser un numero")
        return

    for i in range(len(usuarios)):
        if usuarios[i]["id"] == idEliminar:
            eliminado = usuarios.pop(i)
            print(f"Usuario '{eliminado['usuario']}' eliminado")
            return

    print("No se encontro el usuario")

def mostrarEstadisticas():
    print("\n--- ESTADISTICAS ---")
    total = len(usuarios)
    print(f"Total de usuarios: {total}")

    if total > 0:
        admins = 0
        normales = 0
        for u in usuarios:
            if u["rol"] == "admin":
                admins += 1
            else:
                normales += 1
        print(f"Administradores: {admins}")
        print(f"Usuarios normales: {normales}")

def seleccionarAleatorio():
    print("\n--- USUARIO ALEATORIO ---")
    if len(usuarios) == 0:
        print("Error, no hay usuarios cargados")
        return
    elegido = random.choice(usuarios)
    print(f"Usuario seleccionado: {elegido['usuario']} (rol: {elegido['rol']})")

def menu():
    print("-----------------SISTEMA DE GESTION DEVOPS-----------------")
    print("1. Crear usuario")
    print("2. Listar usuarios")
    print("3. Buscar usuario")
    print("4. Editar usuario")
    print("5. Eliminar usuario")
    print("6. Mostrar estadisticas")
    print("7. Usuario aleatorio")
    print("0. Salir")
    return input("\nSeleccione una opcion: ").strip()

def main():
    while True:
        opc = menu()

        match opc:
            case "1":
                crearUsuario()
            case "2":
                listarUsuarios()
            case "3":
                buscarUsuario()
            case "4":
                editarUsuario()
            case "5":
                eliminarUsuario()
            case "6":
                mostrarEstadisticas()
            case "7":
                seleccionarAleatorio()
            case "0":
                print("Saliendo...")
                break
            case _:
                print("Opcion no valida")

if __name__ == "__main__":
    main()