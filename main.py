
tareas = [] # Aqui se almacenaran las tareas a realizar

def agregar_tarea(tareas, t): # Agrega tareas a la lista
    tareas.append(t)

def ver_tareas(tareas):
    n = 0
    for i in tareas:
        n += 1 
        print(f'\n{n}.- {i}')

def eliminar_tarea(tareas, tarea_eliminada):
    tareas.pop(tarea_eliminada - 1)

         

while True: # Bucle que permanece activo
    print('''
1. Agregar tarea
2. Ver tareas
3. Eliminar tarea
4. Salir
          ''')
    while True:
        try:
            opcion = int(input('Favor ingrese una de las opciones: ')) # aqui se elige la opcion del menu
            break
        except ValueError:
            print('''
            -->La opcion ingresada es incorrecta
            -->Ingresa una opcion del menu
                  ''')
    if opcion == 1: # si la opcion es igual a 1 ejecuta la funcion agregar tarea
        t = input('Favor ingresar la tarea a realizar: ')
        if len(tareas) == 0:
            agregar_tarea(tareas, t)
        else:
            tarea_existente = False
            for i in tareas:
                if t == i:
                    tarea_existente = True
                    break
            if tarea_existente:
                print(f'La tarea {t} ya se encuentra en la lista.')
            else:
                agregar_tarea(tareas, t)
    elif opcion == 2: # si la opcion es igual a 2 se ejecuta el bucle for y muestra el contenido dentro de la lista
        if len(tareas) == 0:
            print('--> La lista se encuentra vacia')
        ver_tareas(tareas)
    elif opcion == 3: # si la opcion es igual a 3 termina el bucle while y termina el programa
        ver_tareas(tareas)
        while True:
            try:
                tarea_eliminada = int(input('Ingrese La tarea a eliminar: '))
                break
            except ValueError:
                print('\nIngrese una opcion numerica\n')
        if len(tareas) <= 0:
            print('-->Lista vacia, no existen tareas a eliminar')
        else:
            if 1 <= tarea_eliminada <= len(tareas):
                t_e = tareas[tarea_eliminada - 1]
                print(f'La tarea {t_e} ha sido eliminada exitosamente')
                eliminar_tarea(tareas, tarea_eliminada)
            else:
                print('La opcion ingresada se encuentra fuera de rango')
    elif opcion == 4:
        print('Gracias por ocupar la app, nos vemos pronto!')
        break
    else:
        print('La opcion ingresada es incorrecta, favor ingresar una opcion correcta') # en caso de que la opcion ingresada no sea 1,2,3 este arrojara un mensaje de error y se debera ingresar nuevamente la opcion


