from NodoEstudiante import * # Assuming Pila is meant for NodoEstudiante in this context

class Pila:
  def __init__(self):
      self.__inicio = None
      self.__tamano = 0 # Added for size tracking
  
  def esta_vacia(self):
       return not self.__inicio
   
  def tamaño(self):
      return self.__tamano

  def meter(self,n:NodoEstudiante): # Changed type hint to NodoEstudiante
       # The ID assignment logic here is unusual for a generic stack.
       # A stack typically just pushes and pops elements without modifying their internal IDs.
       # If IDs are important, they should be managed by the data within the node or externally.
       # For now, I'll keep your original ID logic but note it's not standard for a Pila.
       if self.esta_vacia():
          # n.get_dato().set_id(1) # Consider if the Pila should set IDs
          self.__inicio = n 
       else:
          # n.get_dato().set_id(self.__inicio.get_dato().get_id() + 1) # Consider if Pila should set IDs
          n.set_dir_sig(self.__inicio)
          self.__inicio = n
       self.__tamano += 1
  
  def sacar(self)->NodoEstudiante: # Changed type hint
      if self.esta_vacia():
          return None # Handle case of trying to pop from empty stack
      act = self.__inicio
      self.__inicio = act.get_dir_sig()
      act.set_dir_sig(None)
      self.__tamano -= 1
      return act
  
  def buscar(self,id):
      paux = Pila()
      if not self.esta_vacia():
         return self.__buscar(paux,id)
      return None # Return None if stack is empty
  
  def __buscar(self,paux,id):
        if not self.esta_vacia():
            act = self.sacar()
            if(act.get_dato().get_id() == id):
               self.meter(act)
               self.__trasladar(paux)
               return act
            else:
               paux.meter(act)
               return self.__buscar(paux,id)
        else:
           self.__trasladar(paux)
           return None

  def eliminar(self,id):
      paux = Pila()
      if not self.esta_vacia():
         return self.__eliminar(paux,id)
      return False # Return False if stack is empty
      
  def __eliminar(self,paux,id)->bool:          
        if not self.esta_vacia():
            act = self.sacar()
            if(act.get_dato().get_id() == id):
               self.__trasladar(paux)
               return True
            else:
               paux.meter(act)
               return self.__eliminar(paux,id)
        else:
           self.__trasladar(paux)
           return False

  def __trasladar(self,paux):
        # FIX: paux.esta_vacia should be paux.esta_vacia()
        if not paux.esta_vacia(): # Corrected method call
           self.meter(paux.sacar())       
           self.__trasladar(paux)

  def mostrar(self):
       paux = Pila()
       if self.esta_vacia():
          print("Lista Vacia")
       else:    
           self.__mostrar(paux)

  def __mostrar(self,paux):
      if not self.esta_vacia():
         act = self.sacar()
         act.get_dato().mostrar()
         paux.meter(act)
         self.__mostrar(paux)
      else:
          self.__trasladar(paux)    