dict_planes = {
    'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
    'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
    'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
    'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
    'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
    'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche']
}


dict_inscripciones = {
    'F001': [14000 + 990, 30 + 0],
    'F002': [22000 + 990, 10 + 0],
    'F003': [39000 + 990, 0 + 0],
    'F004': [35000 + 990, 6 + 0],
    'F005': [159000 + 990, 2 + 0],
    'F006': [18000 + 990, 15 + 0]
}



def validar_codigo(codigo, planes_dict):
    if not codigo or codigo.strip() == "":
        return False
    if codigo.strip().upper() in planes_dict:
        return False
    return True

def validar_nombre(nombre):
    return bool(nombre and nombre.strip() != "")

def validar_tipo(tipo):
    return tipo.strip().lower() in ['mensual', 'trimestral', 'anual']

def validar_duracion(duracion):
    try:
        val = int(duracion)
        return val > 0
    except ValueError:
        return False

def validar_piscina(opcion_piscina):
    return opcion_piscina.strip().lower() in ['s', 'n']

def validar_clases(opcion_clases):
    return opcion_clases.strip().lower() in ['s', 'n']

def validar_horario(horario):
    return bool(horario and horario.strip() != "")

def validar_precio(precio):
    try:
        val = int(precio)
        return val > 0
    except ValueError:
        return False

def validar_cupos(cupos):
    try:
        val = int(cupos)
        return val >= 0
    except ValueError:
        return False



def leer_opcion():
    try:
        entrada = input("Ingrese opción: ")
        opcion = int(entrada)
        if 1 <= opcion <= 6:
            return opcion
        else:
            print("Debe seleccionar una opción válida")
            return None
    except ValueError:
        print("Debe seleccionar una opción válida")
        return None


def cupos_tipo(tipo, planes_dict, inscripciones_dict):
    tipo_buscado = tipo.strip().lower()
    total_cupos = 0
    for cod, datos in planes_dict.items():
        if datos[1].lower() == tipo_buscado:
            if cod in inscripciones_dict:
                total_cupos += inscripciones_dict[cod][1]
    print(f"El total de cupos disponibles es: {total_cupos}")


def busqueda_precio(p_min, p_max, planes_dict, inscripciones_dict):
    resultados = []
    for cod, datos_insc in inscripciones_dict.items():
        precio = datos_insc[0]
        cupos = datos_insc[1]
        
        if p_min <= precio <= p_max and cupos > 0:
            if cod in planes_dict:
                nombre_plan = planes_dict[cod][0]
                resultados.append(f"{nombre_plan}--{cod}")
                
    if resultados:
        resultados.sort()
        print(f"Los planes encontrados son: {resultados}")
    else:
        print("No hay planes en ese rango de precios.")


def buscar_codigo(codigo, planes_dict):
    return codigo.strip().upper() in planes_dict


def actualizar_precio(codigo, nuevo_precio, planes_dict, inscripciones_dict):
    cod_upper = codigo.strip().upper()
    if buscar_codigo(cod_upper, planes_dict):
        inscripciones_dict[cod_upper][0] = nuevo_precio
        return True
    return False


def agregar_plan(codigo, nombre, tipo, duracion, piscina, clases, horario, precio, cupos, planes_dict, inscripciones_dict):
    cod_upper = codigo.strip().upper()
    if buscar_codigo(cod_upper, planes_dict):
        return False
        
    bool_piscina = True if piscina.strip().lower() == 's' else False
    bool_clases = True if clases.strip().lower() == 's' else False
    
    planes_dict[cod_upper] = [
        nombre.strip(), 
        tipo.strip().lower(), 
        int(duracion), 
        bool_piscina, 
        bool_clases, 
        horario.strip()
    ]
    inscripciones_dict[cod_upper] = [int(precio), int(cupos)]
    return True


def eliminar_plan(codigo, planes_dict, inscripciones_dict):
    cod_upper = codigo.strip().upper()
    if buscar_codigo(cod_upper, planes_dict):
        del planes_dict[cod_upper]
        del inscripciones_dict[cod_upper]
        return True
    return False



def main():
    while True:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Cupos por tipo de plan")
        print("2. Búsqueda de planes por rango de precio")
        print("3. Actualizar precio de plan")
        print("4. Agregar plan")
        print("5. Eliminar plan")
        print("6. Salir")
        print("=====================================")
        
        opcion = leer_opcion()
        if opcion is None:
            continue
            
        
        if opcion == 1:
            tipo = input("Ingrese tipo de plan a consultar: ")
            cupos_tipo(tipo, dict_planes, dict_inscripciones)
            
        elif opcion == 2:
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    break
                except ValueError:
                    print("Debe ingresar valores enteros")
            while True:
                try:
                    p_max = int(input("Ingrese precio máximo: "))
                    break
                except ValueError:
                    print("Debe ingresar valores enteros")
            busqueda_precio(p_min, p_max, dict_planes, dict_inscripciones)
            
        elif opcion == 3:
            while True:
                cod = input("Ingrese código del plan: ")
                if not buscar_codigo(cod, dict_planes):
                    print("El código no existe")
                else:
                    while True:
                        try:
                            nuevo_p = int(input("Ingrese nuevo precio: "))
                            if nuevo_p > 0:
                                break
                            print("El precio debe ser un valor entero positivo.")
                        except ValueError:
                            print("El precio debe ser un valor entero positivo.")
                    
                    if actualizar_precio(cod, nuevo_p, dict_planes, dict_inscripciones):
                        print("Precio actualizado")
                
                repetir = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                if repetir != 's':
                    break
                    
       
        elif opcion == 4:
            cod = input("Ingrese código del plan: ")
            if not validar_codigo(cod, dict_planes):
                print("Error: Código no cumple con las restricciones de validación o ya existe.")
                continue
                
            nom = input("Ingrese nombre del plan: ")
            if not validar_nombre(nom):
                print("Error: Nombre no cumple con las restricciones de validación.")
                continue
                
            tipo = input("Ingrese tipo (mensual/trimestral/anual): ")
            if not validar_tipo(tipo):
                print("Error: Tipo no cumple con las restricciones de validación.")
                continue
                
            dur = input("Ingrese duración (meses): ")
            if not validar_duracion(dur):
                print("Error: Duración no cumple con las restricciones de validación.")
                continue
                
            pisc = input("¿Incluye acceso a piscina? (s/n): ")
            if not validar_piscina(pisc):
                print("Error: Opción de piscina no cumple con las restricciones de validación.")
                continue
                
            clas = input("¿Incluye clases grupales? (s/n): ")
            if not validar_clases(clas):
                print("Error: Opción de clases no cumple con las restricciones de validación.")
                continue
                
            hor = input("Ingrese horario: ")
            if not validar_horario(hor):
                print("Error: Horario no cumple con las restricciones de validación.")
                continue
                
            pre = input("Ingrese precio: ")
            if not validar_precio(pre):
                print("Error: Precio no cumple con las restricciones de validación.")
                continue
                
            cup = input("Ingrese cupos: ")
            if not validar_cupos(cup):
                print("Error: Cupos no cumple con las restricciones de validación.")
                continue
                
            if agregar_plan(cod, nom, tipo, dur, pisc, clas, hor, pre, cup, dict_planes, dict_inscripciones):
                print("Plan agregado")
            else:
                          print("El código ya existe")

        elif opcion == 5:
            cod = input("Ingrese código del plan que desea eliminar: ")
            if eliminar_plan(cod,dict_planes,dict_inscripciones):
                print("Plan Eliminado")
            else:
                print("El codigo no existe")

        elif opcion == 6:
            print("Programa finalizado")
            break
if __name__ == '__main__':
    main()