class CuentaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self._titular = titular # Atributo privado
        if saldo_inicial < 0:
            raise ValueError("El saldo inicial no puede ser negativo")
        self._saldo = float(saldo_inicial) # Atributo privado

    # Propiedad titular (Solo lectura)
    @property
    def titular(self):
        return self._titular

    # Propiedad saldo (Lectura y Escritura con validación)
    @property
    def saldo(self):
        return self._saldo

    @saldo.setter
    def saldo(self, valor):
        if valor < 0:
            raise ValueError("El saldo no puede ser negativo")
        self._saldo = float(valor)

    def depositar(self, cantidad):
        if cantidad > 0:
            self._saldo += cantidad
            return True
        return False

    def retirar(self, cantidad):
        if 0 < cantidad <= self._saldo:
            self._saldo -= cantidad
            return True
        return False

# --- PRUEBAS DEL TALLER ---
try:
    mi_cuenta = CuentaBancaria("Kimberly", 1000)
    print(f"Titular: {mi_cuenta.titular}")
    print(f"Saldo actual: ${mi_cuenta.saldo}")

    mi_cuenta.depositar(500)
    print(f"Saldo después de depósito: ${mi_cuenta.saldo}")

    if mi_cuenta.retirar(200):
        print(f"Retiro exitoso. Nuevo saldo: ${mi_cuenta.saldo}")

    # Prueba de error (quitar el comentario para ver el error)
    # mi_cuenta.saldo = -50 
except ValueError as e:
    print(f"Error detectado: {e}")