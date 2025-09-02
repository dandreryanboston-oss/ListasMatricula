from NodoEstudiante import *
class ListaEnlazadaEstudiantes:  
   def __init__(self):
      self.__inicio = None
      self.__fin    = None
      self.__tamano = 0 
      self.__id_counter = 1 # Contador de ID para garantizar unicidad

   def esta_vacia(self):
       return not self.__inicio
   
   def tamaño(self):
       return self.__tamano

   def adicionarFinal(self,n:NodoEstudiante):
       n.get_dato().set_id(self.__id_counter) # Asignar ID único
       self.__id_counter += 1

       if self.esta_vacia():
          self.__inicio = self.__fin = n 
       else:
          self.__fin.set_dir_sig(n)
          self.__fin = n
       self.__tamano += 1
   
   def adicionarPrincipio(self,n:NodoEstudiante):
       n.get_dato().set_id(self.__id_counter) # Asignar ID único
       self.__id_counter += 1
       
       if self.esta_vacia():
          self.__inicio = self.__fin = n 
       else:
          n.set_dir_sig(self.__inicio)
          self.__inicio = n
       self.__tamano += 1
   
   def buscar(self,id)->NodoEstudiante:
       if self.esta_vacia():
          return None
       else:
          return self.__buscar(id,self.__inicio)

   def __buscar(self,id,aux:NodoEstudiante)->NodoEstudiante:
      if not aux:
         return None
      else:
         if id == aux.get_dato().get_id():
            return aux
         else:
            return self.__buscar(id,aux.get_dir_sig())
           
   def modificar(self,id)->bool:
       n = self.buscar(id)
       if not n:
          return False
       else:
          n.get_dato().leer()
          return True

   def eliminar(self,id)->bool:
       if self.esta_vacia():
          return False
       else:
          result = self.__eliminar(None,self.__inicio,id)
          if result:
              self.__tamano -= 1
          return result

   def __eliminar(self,ant:NodoEstudiante,act:NodoEstudiante,id)->bool:
      if not act:
         return False
      elif id == act.get_dato().get_id():
         if act == self.__inicio:
            self.__inicio = act.get_dir_sig()
            if not self.__inicio: # Si la lista queda vacía
                self.__fin = None
            act.set_dir_sig(None)
            return True
         else:
            ant.set_dir_sig(act.get_dir_sig())
            if act == self.__fin:
               self.__fin = ant
            act.set_dir_sig(None)
            return True   
      else:
         return self.__eliminar(act,act.get_dir_sig(),id)            
   
   def mostrar(self):
       if self.esta_vacia():
          print("Lista Vacia")
       else:
          self.__mostrar(self.__inicio) 
   
   def __mostrar(self,aux:NodoEstudiante):
         if not aux:
            return
         else:
            aux.get_dato().mostrar()
            self.__mostrar(aux.get_dir_sig())   

   def get_all_nodes(self):
       """Generador que devuelve todos los nodos de la lista."""
       current = self.__inicio
       while current:
           yield current
           current = current.get_dir_sig()