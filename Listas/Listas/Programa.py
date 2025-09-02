class Programa:
    #constructor
    def __init__(self):
        self.__id = 0
        self.__nombre = ""
    #get
    def get_id(self)->int:
        return self.__id
    def get_nombre(self)->str:
        return self.__nombre
    #set
    def set_id(self,id:int)->None:
        self.__id = id
    def set_nombre(self,nombre:str)->None:
        self.__nombre = nombre
    #acciones
    def leer(self):
        self.__nombre   = input("Nombre del programa:")
    
    def mostrar(self):
        print(f"ID: {self.__id}, Nombre: {self.__nombre}")