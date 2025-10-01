

import uuid
from datetime import datetime

class Libro:
    """Representa un libro en la biblioteca del usuario."""
    
    def __init__(self, titulo, autor="Desconocido", tipo="Sin categoría", estado="disponible", 
                 id_libro=None, fecha_agregado=None, total_prestamos=0):
        # Generar un ID si no se proporciona (para libros nuevos)
        self.id = id_libro if id_libro else str(uuid.uuid4())[:8]
        
        self.titulo = titulo
        self.autor = autor
        self.tipo = tipo
        self.estado = estado
        
        # Registrar la fecha de creación/adición
        self.fecha_agregado = fecha_agregado if fecha_agregado else datetime.now().isoformat()
        
        # Estadísticas y estado
        self.total_prestamos = total_prestamos

    def __repr__(self):
        """Representación formal para depuración."""
        return f"Libro(id='{self.id}', titulo='{self.titulo}', autor='{self.autor}', estado='{self.estado}')"

    def to_dict(self):
        """Convierte la instancia de Libro a un diccionario para guardar en la base de datos."""
        return {
            "id": self.id,
            "titulo": self.titulo,
            "autor": self.autor,
            "tipo": self.tipo,
            "estado": self.estado,
            "fecha_agregado": self.fecha_agregado,
            "total_prestamos": self.total_prestamos,
        }

    def prestar(self):
        """Marca el libro como prestado e incrementa el contador."""
        if self.estado == "disponible":
            self.estado = "prestado"
            self.total_prestamos += 1
            return True
        return False
    
    def devolver(self):
        """Marca el libro como disponible."""
        if self.estado == "prestado":
            self.estado = "disponible"
            return True
        return False


class User:
    def __init__(self, user_id, name):
        pass
