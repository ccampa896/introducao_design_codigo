class MyClass:
    
    # método público
    def registry(self) -> None:
        print("Start process")
        self.__verify()
        self.__verify_registry()
        self.__insert_data()
    
    # método privado
    def __verify(self) -> None:
        print("verify data")
    
    def __verify_registry(self) -> None:
        print("verify registry")
    
    def __insert_data(self) -> None:
        print("insert in database")

obj = MyClass()
obj.registry()