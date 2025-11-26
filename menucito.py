
print("----------------------------MENU----------------------------")
print("Opciones: ")
print("1: ¿Porque ciencia de datos?")
print("2: Librerias comunes para ciencia de datos")

try:
    opcion = int(input("Selecciona una de las opciones: "))
    if(opcion == 1):
        print("----------------------------OPCION 1----------------------------")
        print("Porque permite obtener informacion de utilidad a partir de grandes volumnes de datos, mediante un enfoque multidisciplinario. \n" \
            "Respondiendo a preguntas como: \n" \
            "¿qué pasó?, ¿por qué pasó?, ¿qué pasará? y ¿qué se puede hacer con los resultados?.\n" \
            "Esta informacion nos puede ayudar en sectores como la medicina para la segmentacion de pacientes, \n" \
            "marketing para identificar patrones de compra de los clientes,\n" \
            "telecomunicaciones en la deteccion de fraude electronico, \n" \
            "compañias de seguro para predecir clientes que pueden adquirir nuevas polizas.")
    elif(opcion == 2):
        print("----------------------------OPCION 2----------------------------")
        print("Pandas: permite manipular y análizar datos \n" \
            "Matplotlib: permite crear gráficos estáticos \n" \
            "Numpy: permite hacer cálculos numéricos con matrices \n" \
            "Seaborn: permite crear gráficos estadísticos \n" \
            "Sckit-learn: fundamental para tareas de aprendizaje automático")
except ValueError:
    print("SOlo puedes ingresar numeros")