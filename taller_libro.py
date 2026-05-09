class Libro:
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
        self.disponible = True # Inicialmente True

    def prestar(self):
        if self.disponible:
            self.disponible = False
            return f"📖 El libro '{self.titulo}' ha sido prestado con éxito."
        else:
            return f"❌ El libro '{self.titulo}' no está disponible actualmente."

    def devolver(self):
        if not self.disponible:
            self.disponible = True
            return f"✅ El libro '{self.titulo}' ha sido devuelto."
        else:
            return f"⚠️ El libro '{self.titulo}' ya estaba en la biblioteca."

    def informacion(self):
        estado = "Disponible" if self.disponible else "Prestado"
        return f"Título: {self.titulo} | Autor: {self.autor} | Páginas: {self.paginas} | Estado: {estado}"

# --- PRUEBAS DEL TALLER ---
libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 496)
libro2 = Libro("Python Crash Course", "Eric Matthes", 544)

print(libro1.informacion())
print(libro1.prestar())
print(libro1.informacion())
print(libro1.devolver())

print("-" * 30)
print(libro2.informacion())
print(libro2.prestar())
print(libro2.prestar()) # Intento de prestar un libro ya prestado