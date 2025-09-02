from Programa import Programa  # <- ESTA LÍNEA ES LA CORRECCIÓN

class NodoPrograma():
    def __init__(self):
        self.__dato    = Programa()
        self.__dir_sig = None

    def get_dato(self) -> Programa:
        return self.__dato

    def get_dir_sig(self):
        return self.__dir_sig
    
    def set_dato(self, dato: Programa):
        self.__dato = dato
  
    def set_dir_sig(self, dir_sig):
        self.__dir_sig = dir_sig