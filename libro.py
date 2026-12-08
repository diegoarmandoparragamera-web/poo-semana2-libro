class Libro:
    # __init__ es el constructor: se ejecuta automáticamente al crear un objeto
    def __init__(self, titulo, autor, total_paginas):
        self.titulo = titulo
        self.autor = autor
        self.total_paginas = total_paginas
        self._paginas_leidas = 0  # Atributo protegido para controlar el avance

    def leer_paginas(self, cantidad):
        # Validamos que no se ingresen números negativos o cero
        if cantidad <= 0:
            print(f"[{self.titulo}] Ingresa un número de páginas mayor que 0.")
            return

        # Evitamos superar el total de páginas del libro
        if self._paginas_leidas + cantidad > self.total_paginas:
            restantes = self.total_paginas - self._paginas_leidas
            print(
                f"[{self.titulo}] No puedes leer {cantidad} páginas; "
                f"solo te faltan {restantes} páginas."
            )
            return

        self._paginas_leidas += cantidad
        print(
            f"[{self.titulo}] Leíste {cantidad} páginas. "
            f"Llevas {self._paginas_leidas} de {self.total_paginas}."
        )

    def mostrar_resumen(self):
        porcentaje = (self._paginas_leidas / self.total_paginas) * 100
        return (
            f"Título: {self.titulo} | Autor: {self.autor} | "
            f"Progreso: {self._paginas_leidas}/{self.total_paginas} ({porcentaje:.1f}%)"
        )


# Creamos dos objetos distintos a partir de la clase Libro
libro1 = Libro("Think Python", "Allen B. Downey", 240)
libro2 = Libro("Clean Code", "Robert C. Martin", 464)

# Probamos los métodos con el primer objeto
libro1.leer_paginas(40)
libro1.leer_paginas(20)
print(libro1.mostrar_resumen())
print("-" * 50)

# Probamos los métodos con el segundo objeto (incluyendo un intento que supera el total)
libro2.leer_paginas(100)
libro2.leer_paginas(500)
print(libro2.mostrar_resumen())