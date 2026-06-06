class Cajero:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo
    
    def consultar_saldo(self):
        print(f"Saldo actual: {self.saldo}")
    
    def depositar(self):
        monto = float(input("Ingrese el monto a depositar: "))

        if monto > 0:
            self.saldo += monto
            print("Deposito realizado exitosamente.")
        else:
            print("Monto Invalido")

    def retirar(self):
        monto = float(input("Ingrese el monto a retirar: "))

        if monto <= 0:
            print("Monto invalido")

        elif monto > self.saldo:
            print("Fondos insuficientes")

        else:
            self.saldo -= monto
            print("Retiro Realizado Correctamente")
    
    def menu(self):

        while True:
            print("\n=====CAJERO AUTOMATICO=====")
            print("1. Consultar Saldo")
            print("2. Depositar")
            print("3. Retirar")
            print("4. Salir")
            
            opcion = input("Seleccione una opcion: ")

            if opcion == "1":
                self.consultar_saldo()
            
            elif opcion == "2":
                self.depositar()
            
            elif opcion == "3":
                self.retirar()
            
            elif opcion == "4":
                print("Gracias por usar el cajero")
                break

            else:
                print("Opcion no valida")

cliente = Cajero("Bryan", 100000)
cliente.menu()

        

        