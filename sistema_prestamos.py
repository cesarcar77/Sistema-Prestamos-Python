class Equipo:
    def __init__(self, id_equipo, nombre, marca):
        self.id_equipo = id_equipo
        self.nombre = nombre
        self.marca = marca
        # Encapsulación: El estado es privado (__), no se cambia directamente
        self.__disponible = True 

    # Getter para ver disponibilidad
    def esta_disponible(self):
        return self.__disponible

    # Métodos para modificar el estado (Encapsulación funcional)
    def prestar(self):
        if self.__disponible:
            self.__disponible = False
            return True
        return False

    def devolver(self):
        self.__disponible = True

    def __str__(self):
        estado = "Disponible" if self.__disponible else "Prestado"
        return f"[{self.id_equipo}] {self.nombre} ({self.marca}) - Estado: {estado}"


class Usuario:
    def __init__(self, documento, nombre, rol):
        self.documento = documento
        self.nombre = nombre
        self.rol = rol # Ej: 'Aprendiz' o 'Instructor'

    def __str__(self):
        return f"{self.nombre} ({self.rol})"


class Prestamo:
    def __init__(self, equipo, usuario, fecha_salida):
        self.equipo = equipo
        self.usuario = usuario
        self.fecha_salida = fecha_salida
        self.__activo = True # Encapsulado: El préstamo inicia activo

    def finalizar_prestamo(self):
        self.__activo = False
        self.equipo.devolver()

    def consultar_estado(self):
        return "Activo" if self.__activo else "Finalizado"
    
class GestionPrestamos:
    def __init__(self):
        self.inventario = [] # Lista de objetos Equipo
        self.usuarios = {}    # Diccionario de usuarios {documento: objeto Usuario}
        self.prestamos_registrados = []

    def registrar_equipo(self, equipo):
        self.inventario.append(equipo)

    def registrar_usuario(self, usuario):
        self.usuarios[usuario.documento] = usuario

    def realizar_prestamo(self, id_equipo, documento_usuario, fecha):
        equipo = next((e for e in self.inventario if e.id_equipo == id_equipo), None)
        usuario = self.usuarios.get(documento_usuario)

        if equipo and usuario and equipo.esta_disponible():
            nuevo_p = Prestamo(equipo, usuario, fecha)
            equipo.prestar()
            self.prestamos_registrados.append(nuevo_p)
            print(f"✅ Préstamo exitoso: {equipo.nombre} entregado a {usuario.nombre}")
        else:
            print("❌ No se pudo realizar el préstamo. Verifique disponibilidad o datos.") 

# --- PRUEBAS ---
sistema = GestionPrestamos()

# Registrar datos
pc1 = Equipo("PC001", "Laptop", "HP")
user1 = Usuario("102030", "Kimberly", "Aprendiz")

sistema.registrar_equipo(pc1)
sistema.registrar_usuario(user1)

# Mostrar inventario inicial
print(pc1)

# Ejecutar proceso
sistema.realizar_prestamo("PC001", "102030", "2026-05-07")

# Mostrar estado final
print(pc1)  