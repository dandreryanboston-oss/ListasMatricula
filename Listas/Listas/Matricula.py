import os
from ListaEnlazadaEstudiantes import *
from ListaEnlazadaProgramas import *
# from pila import * # Pila is not directly used in Matricula class logic

class Matricula:
    def __init__(self):
        self.lista_estudiantes = ListaEnlazadaEstudiantes()
        self.lista_programas = ListaEnlazadaProgramas()

    def inscribir_estudiante(self, estudiante: NodoEstudiante):
        # The ID assignment logic is in ListaEnlazadaEstudiantes.adicionarFinal
        self.lista_estudiantes.adicionarFinal(estudiante)

    def inscribir_programa(self, programa: NodoPrograma):
        # The ID assignment logic is in ListaEnlazadaProgramas.adicionarFinal
        self.lista_programas.adicionarFinal(programa)

    def matricular_estudiante_programa(self, estudiante_id: int, programa_id: int):
        """Matricula un estudiante en un programa.
        Asume que el estudiante y el programa existen."""
        
        estudiante_encontrado_nodo = self.lista_estudiantes.buscar(estudiante_id)
        programa_encontrado_nodo = self.lista_programas.buscar(programa_id)

        if not estudiante_encontrado_nodo:
            print(f"Error: Estudiante con ID {estudiante_id} no encontrado.")
            return False
        if not programa_encontrado_nodo:
            print(f"Error: Programa con ID {programa_id} no encontrado.")
            return False

        # Check if student is already in a program
        if estudiante_encontrado_nodo.get_dato().get_programa() is not None:
            print(f"Advertencia: Estudiante {estudiante_id} ya está matriculado en otro programa. Desmatriculando primero.")
            estudiante_encontrado_nodo.get_dato().set_programa(None)


        # Assign the program (NodoPrograma) to the student's data
        estudiante_encontrado_nodo.get_dato().set_programa(programa_encontrado_nodo)
        print(f"Estudiante {estudiante_id} matriculado en programa {programa_id}.")
        return True

    def porcentaje_estudiantes_por_programa(self):
        """Calcula el porcentaje de estudiantes por programa."""
        total_estudiantes = self.lista_estudiantes.tamaño()
        if total_estudiantes == 0:
            return {}

        estudiantes_por_programa_count = {}
        for programa_nodo in self.lista_programas.get_all_nodes():
            programa_name = programa_nodo.get_dato().get_nombre()
            estudiantes_por_programa_count[programa_name] = 0

        # Iterate through all students to count them per program
        for estudiante_nodo in self.lista_estudiantes.get_all_nodes():
            programa_asignado = estudiante_nodo.get_dato().get_programa()
            if programa_asignado:
                programa_name = programa_asignado.get_dato().get_nombre()
                if programa_name in estudiantes_por_programa_count:
                    estudiantes_por_programa_count[programa_name] += 1
            # else: print(f"Estudiante {estudiante_nodo.get_dato().get_id()} no matriculado.") # For debugging

        porcentaje = {}
        for programa_name, num_estudiantes in estudiantes_por_programa_count.items():
            porcentaje[programa_name] = (num_estudiantes / total_estudiantes) * 100
        return porcentaje

    def estudiantes_mujeres_menor_edad_programa(self, programa_id: int):
        """Determina el número de estudiantes mujeres de menor edad en un programa."""
        programa_encontrado_nodo = self.lista_programas.buscar(programa_id)
        if not programa_encontrado_nodo:
            print(f"Error: Programa con ID {programa_id} no encontrado.")
            return 0

        count_mujeres_menor_edad = 0
        for estudiante_nodo in self.lista_estudiantes.get_all_nodes():
            estudiante_data = estudiante_nodo.get_dato()
            
            # Check if the student is matriculated in this program
            if estudiante_data.get_programa() and \
               estudiante_data.get_programa().get_dato().get_id() == programa_id:
                
                if estudiante_data.get_sexo().lower() == "f" and estudiante_data.get_edad() < 18:
                    count_mujeres_menor_edad += 1

        return count_mujeres_menor_edad

    def eliminar_programa(self, programa_id: int):
        """Elimina un programa y desmatricula a los estudiantes."""
        programa_encontrado_nodo = self.lista_programas.buscar(programa_id)
        if not programa_encontrado_nodo:
            print(f"Error: Programa con ID {programa_id} no encontrado.")
            return False

        # Desmatricula a los estudiantes del programa antes de eliminarlo
        for estudiante_nodo in self.lista_estudiantes.get_all_nodes():
            if estudiante_nodo.get_dato().get_programa() and \
               estudiante_nodo.get_dato().get_programa().get_dato().get_id() == programa_id:
                estudiante_nodo.get_dato().set_programa(None)  # Eliminar la referencia al programa
        
        # Eliminar el programa de la lista de programas
        if self.lista_programas.eliminar(programa_id):
            print(f"Programa con ID {programa_id} eliminado y estudiantes desmatriculados.")
            return True
        else:
            print(f"Error al eliminar el programa con ID {programa_id}.")
            return False

    def mostrar_matricula(self):
      """Muestra el estado actual de las matriculas."""
      print("\n--- Estado de Matrículas ---")
      print("\nEstudiantes:")
      if self.lista_estudiantes.esta_vacia():
          print("  (No hay estudiantes inscritos)")
      else:
          for estudiante_nodo in self.lista_estudiantes.get_all_nodes():
            estudiante_nodo.get_dato().mostrar()

      print("\nProgramas:")
      if self.lista_programas.esta_vacia():
          print("  (No hay programas inscritos)")
      else:
          for programa_nodo in self.lista_programas.get_all_nodes():
            programa_nodo.get_dato().mostrar()


if __name__ == '__main__':
    matricula = Matricula()

    # Ejemplo de uso
    print("--- Inscribiendo Estudiantes y Programas ---")
    estudiante1_data = Estudiante()
    estudiante1_data.set_id(101) # Manually setting ID for clarity, list will re-assign
    estudiante1_data.set_nombres("Juan")
    estudiante1_data.set_apellidos("Pérez")
    estudiante1_data.set_edad(20)
    estudiante1_data.set_sexo("m")
    estudiante1 = NodoEstudiante()
    estudiante1.set_dato(estudiante1_data)

    estudiante2_data = Estudiante()
    estudiante2_data.set_id(102) # Manually setting ID
    estudiante2_data.set_nombres("María")
    estudiante2_data.set_apellidos("González")
    estudiante2_data.set_edad(17)
    estudiante2_data.set_sexo("f")
    estudiante2 = NodoEstudiante()
    estudiante2.set_dato(estudiante2_data)

    estudiante3_data = Estudiante()
    estudiante3_data.set_id(103) # Manually setting ID
    estudiante3_data.set_nombres("Ana")
    estudiante3_data.set_apellidos("López")
    estudiante3_data.set_edad(19)
    estudiante3_data.set_sexo("f")
    estudiante3 = NodoEstudiante()
    estudiante3.set_dato(estudiante3_data)

    programa1_data = Programa()
    programa1_data.set_id(1) # Manually setting ID
    programa1_data.set_nombre("Informática")
    programa1 = NodoPrograma()
    programa1.set_dato(programa1_data)

    programa2_data = Programa()
    programa2_data.set_id(2) # Manually setting ID
    programa2_data.set_nombre("Matemáticas")
    programa2 = NodoPrograma()
    programa2.set_dato(programa2_data)
    
    matricula.inscribir_estudiante(estudiante1)
    matricula.inscribir_estudiante(estudiante2)
    matricula.inscribir_estudiante(estudiante3)
    matricula.inscribir_programa(programa1)
    matricula.inscribir_programa(programa2)
    matricula.mostrar_matricula()

    print("\n--- Matriculando Estudiantes en Programas ---")
    matricula.matricular_estudiante_programa(1, 1) # Juan en Informática
    matricula.matricular_estudiante_programa(2, 2) # María en Matemáticas
    matricula.matricular_estudiante_programa(3, 1) # Ana en Informática
    matricula.matricular_estudiante_programa(1, 2) # Juan cambia a Matemáticas
    matricula.mostrar_matricula()

    print("\n--- Calculando Porcentaje de Estudiantes por Programa ---")
    porcentaje = matricula.porcentaje_estudiantes_por_programa()
    print("Porcentaje de estudiantes por programa:", porcentaje)

    print("\n--- Estudiantes Mujeres de Menor Edad en Programa ---")
    num_estudiantes_mujeres_menor_edad_prog1 = matricula.estudiantes_mujeres_menor_edad_programa(1)
    print(f"Número de estudiantes mujeres de menor edad en el programa 'Informática' (ID 1): {num_estudiantes_mujeres_menor_edad_prog1}")
    num_estudiantes_mujeres_menor_edad_prog2 = matricula.estudiantes_mujeres_menor_edad_programa(2)
    print(f"Número de estudiantes mujeres de menor edad en el programa 'Matemáticas' (ID 2): {num_estudiantes_mujeres_menor_edad_prog2}")

    print("\n--- Eliminando un Programa ---")
    matricula.eliminar_programa(1) # Eliminar Informática

    print("\n--- Estado de Matrícula Después de Eliminar Programa ---")
    matricula.mostrar_matricula()
    print("\n--- Recalculando Porcentaje de Estudiantes por Programa ---")
    porcentaje_after_delete = matricula.porcentaje_estudiantes_por_programa()
    print("Porcentaje de estudiantes por programa (después de eliminar):", porcentaje_after_delete)