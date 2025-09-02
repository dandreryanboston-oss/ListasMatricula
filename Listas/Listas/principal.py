import os
from ListaEnlazadaEstudiantes import *
from ListaEnlazadaProgramas import *
from Estudiante import Estudiante
from Programa import Programa

class Matricula:
    def __init__(self):
        self.lista_estudiantes = ListaEnlazadaEstudiantes()
        self.lista_programas = ListaEnlazadaProgramas()

    def inscribir_estudiante(self, estudiante_nodo: NodoEstudiante):
        self.lista_estudiantes.adicionarFinal(estudiante_nodo)
        print(f"Estudiante '{estudiante_nodo.get_dato().get_nombres()}' inscrito con ID: {estudiante_nodo.get_dato().get_id()}")

    def inscribir_programa(self, programa_nodo: NodoPrograma):
        self.lista_programas.adicionarFinal(programa_nodo)
        print(f"Programa '{programa_nodo.get_dato().get_nombre()}' inscrito con ID: {programa_nodo.get_dato().get_id()}")

    def matricular_estudiante_programa(self, estudiante_id: int, programa_id: int):
        """Matricula un estudiante en un programa."""
        estudiante_encontrado_nodo = self.lista_estudiantes.buscar(estudiante_id)
        programa_encontrado_nodo = self.lista_programas.buscar(programa_id)

        if not estudiante_encontrado_nodo:
            print(f"Error: Estudiante con ID {estudiante_id} no encontrado.")
            return False
        if not programa_encontrado_nodo:
            print(f"Error: Programa con ID {programa_id} no encontrado.")
            return False

        # Si el estudiante ya está en un programa, se cambia.
        if estudiante_encontrado_nodo.get_dato().get_programa() is not None:
            print(f"Advertencia: Estudiante {estudiante_id} ya estaba matriculado. Se cambiará al nuevo programa.")
        
        estudiante_encontrado_nodo.get_dato().set_programa(programa_encontrado_nodo)
        print(f"Estudiante {estudiante_id} matriculado exitosamente en programa {programa_id}.")
        return True

    def porcentaje_estudiantes_por_programa(self):
        """Calcula y muestra el porcentaje de estudiantes por programa."""
        total_estudiantes = self.lista_estudiantes.tamaño()
        if total_estudiantes == 0:
            print("No hay estudiantes para calcular porcentajes.")
            return

        print("\n--- Porcentaje de Estudiantes por Programa ---")
        estudiantes_por_programa_count = {}
        for programa_nodo in self.lista_programas.get_all_nodes():
            programa_id = programa_nodo.get_dato().get_id()
            estudiantes_por_programa_count[programa_id] = 0

        for estudiante_nodo in self.lista_estudiantes.get_all_nodes():
            programa_asignado = estudiante_nodo.get_dato().get_programa()
            if programa_asignado:
                programa_id = programa_asignado.get_dato().get_id()
                if programa_id in estudiantes_por_programa_count:
                    estudiantes_por_programa_count[programa_id] += 1
        
        for programa_nodo in self.lista_programas.get_all_nodes():
            programa_id = programa_nodo.get_dato().get_id()
            programa_nombre = programa_nodo.get_dato().get_nombre()
            num_estudiantes = estudiantes_por_programa_count.get(programa_id, 0)
            porcentaje = (num_estudiantes / total_estudiantes) * 100
            print(f"- {programa_nombre} (ID: {programa_id}): {num_estudiantes} estudiantes ({porcentaje:.2f}%)")

    def estudiantes_mujeres_menor_edad_programa(self, programa_id: int):
        """Determina el número de estudiantes mujeres de menor edad en un programa."""
        programa_encontrado_nodo = self.lista_programas.buscar(programa_id)
        if not programa_encontrado_nodo:
            print(f"Error: Programa con ID {programa_id} no encontrado.")
            return 0

        count = 0
        for estudiante_nodo in self.lista_estudiantes.get_all_nodes():
            estudiante_data = estudiante_nodo.get_dato()
            
            if estudiante_data.get_programa() and \
               estudiante_data.get_programa().get_dato().get_id() == programa_id:
                if estudiante_data.get_sexo().lower() == "f" and estudiante_data.get_edad() < 18:
                    count += 1
        return count

    def eliminar_programa(self, programa_id: int):
        """Elimina un programa y desmatricula a los estudiantes asociados."""
        if not self.lista_programas.buscar(programa_id):
            print(f"Error: Programa con ID {programa_id} no encontrado.")
            return False

        # Desmatricular estudiantes
        for estudiante_nodo in self.lista_estudiantes.get_all_nodes():
            if estudiante_nodo.get_dato().get_programa() and \
               estudiante_nodo.get_dato().get_programa().get_dato().get_id() == programa_id:
                estudiante_nodo.get_dato().set_programa(None)
        
        if self.lista_programas.eliminar(programa_id):
            print(f"Programa con ID {programa_id} eliminado y estudiantes desmatriculados.")
            return True
        else:
            # Esto no debería ocurrir si la búsqueda inicial fue exitosa.
            print(f"Error inesperado al eliminar el programa con ID {programa_id}.")
            return False

    def mostrar_matricula(self):
      """Muestra el estado actual de estudiantes y programas."""
      print("\n--- Estado de Matrículas ---")
      print("\nEstudiantes Inscritos:")
      if self.lista_estudiantes.esta_vacia():
          print("  (No hay estudiantes inscritos)")
      else:
          self.lista_estudiantes.mostrar()

      print("\nProgramas Académicos:")
      if self.lista_programas.esta_vacia():
          print("  (No hay programas inscritos)")
      else:
          self.lista_programas.mostrar()

def poblar_datos_iniciales(matricula: Matricula):
    print("--- Poblando datos iniciales ---")
    # Inscribir Programas
    programas_nombres = ["Ingeniería de Sistemas", "Medicina", "Derecho", "Arquitectura"]
    for nombre in programas_nombres:
        programa_data = Programa()
        programa_data.set_nombre(nombre)
        programa_nodo = NodoPrograma()
        programa_nodo.set_dato(programa_data)
        matricula.inscribir_programa(programa_nodo)

    # Inscribir Estudiantes
    estudiantes_data = [
        ("Juan", "Pérez", 20, "m"), ("María", "González", 17, "f"),
        ("Carlos", "Rodríguez", 22, "m"), ("Ana", "Martínez", 19, "f"),
        ("Lucía", "Hernández", 16, "f"), ("Pedro", "López", 21, "m"),
        ("Sofía", "García", 20, "f"), ("David", "Sánchez", 18, "m"),
        ("Elena", "Ramírez", 17, "f"), ("Miguel", "Torres", 23, "m")
    ]
    for nombres, apellidos, edad, sexo in estudiantes_data:
        estudiante_data = Estudiante()
        estudiante_data.set_nombres(nombres)
        estudiante_data.set_apellidos(apellidos)
        estudiante_data.set_edad(edad)
        estudiante_data.set_sexo(sexo)
        estudiante_nodo = NodoEstudiante()
        estudiante_nodo.set_dato(estudiante_data)
        matricula.inscribir_estudiante(estudiante_nodo)

    # Matricular Estudiantes en Programas (Estudiante ID, Programa ID)
    matriculas = [(1, 1), (2, 2), (3, 1), (4, 3), (5, 1), (6, 4), (7, 3), (8, 2), (9, 2), (10, 4)]
    print("\n--- Matriculando Estudiantes ---")
    for est_id, prog_id in matriculas:
        matricula.matricular_estudiante_programa(est_id, prog_id)
    print("\n--- Datos iniciales cargados ---\n")

def main():
    matricula = Matricula()
    poblar_datos_iniciales(matricula)

    while True:
        print("\n===== MENÚ PRINCIPAL DE MATRÍCULA =====")
        print("1. Mostrar estado de matrículas (Estudiantes y Programas)")
        print("2. Matricular estudiante en un programa")
        print("3. Calcular porcentaje de estudiantes por programa")
        print("4. Contar mujeres menores de edad en un programa")
        print("5. Eliminar un programa (y desmatricular estudiantes)")
        print("6. Inscribir nuevo estudiante")
        print("7. Inscribir nuevo programa")
        print("8. Salir")
        
        opc = input("Digite la opción: ")

        if opc == '1':
            matricula.mostrar_matricula()
        elif opc == '2':
            try:
                est_id = int(input("Ingrese el ID del estudiante a matricular: "))
                prog_id = int(input("Ingrese el ID del programa: "))
                matricula.matricular_estudiante_programa(est_id, prog_id)
            except ValueError:
                print("Error: Ingrese IDs numéricos válidos.")
        elif opc == '3':
            matricula.porcentaje_estudiantes_por_programa()
        elif opc == '4':
            try:
                prog_id = int(input("Ingrese el ID del programa a consultar: "))
                cantidad = matricula.estudiantes_mujeres_menor_edad_programa(prog_id)
                print(f"El programa con ID {prog_id} tiene {cantidad} estudiante(s) mujer(es) menor(es) de edad.")
            except ValueError:
                print("Error: Ingrese un ID numérico válido.")
        elif opc == '5':
            try:
                prog_id = int(input("Ingrese el ID del programa a eliminar: "))
                matricula.eliminar_programa(prog_id)
            except ValueError:
                print("Error: Ingrese un ID numérico válido.")
        elif opc == '6':
            print("Inscribiendo nuevo estudiante:")
            nuevo_estudiante_data = Estudiante()
            nuevo_estudiante_data.leer()
            nuevo_estudiante_nodo = NodoEstudiante()
            nuevo_estudiante_nodo.set_dato(nuevo_estudiante_data)
            matricula.inscribir_estudiante(nuevo_estudiante_nodo)
        elif opc == '7':
            print("Inscribiendo nuevo programa:")
            nuevo_programa_data = Programa()
            nuevo_programa_data.leer()
            nuevo_programa_nodo = NodoPrograma()
            nuevo_programa_nodo.set_dato(nuevo_programa_data)
            matricula.inscribir_programa(nuevo_programa_nodo)
        elif opc == '8':
            print("Saliendo del programa.")
            break
        else:
            print("Opción no válida. Intente de nuevo.")

if __name__ == '__main__':
    main()