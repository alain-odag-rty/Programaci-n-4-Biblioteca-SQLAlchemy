from sqlalchemy import create_engine, Column, Integer, String, or_
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy.exc import SQLAlchemyError


# Configuracion de MariaDB
USUARIO = "root"
CONTRASENA = "123456"
HOST = "localhost"
PUERTO = "3306"
BASE_DATOS = "biblioteca"

URL = (
    f"mysql+pymysql://{USUARIO}:{CONTRASENA}"
    f"@{HOST}:{PUERTO}/{BASE_DATOS}"
)

engine = create_engine(URL)
Session = sessionmaker(bind=engine)
Base = declarative_base()


# Modelo de la tabla libros
class Libro(Base):

    __tablename__ = "libros"

    id = Column(Integer, primary_key=True, autoincrement=True)
    titulo = Column(String(200), nullable=False)
    autor = Column(String(150), nullable=False)
    genero = Column(String(100), nullable=False)
    estado = Column(String(20), nullable=False)


# Clase principal
class Biblioteca:

    def __init__(self):
        Base.metadata.create_all(engine)

    def agregar_libro(self, titulo, autor, genero, estado):

        try:
            with Session() as session:

                libro = Libro(
                    titulo=titulo,
                    autor=autor,
                    genero=genero,
                    estado=estado
                )

                session.add(libro)
                session.commit()

                print("\nLibro agregado correctamente.")

        except SQLAlchemyError as e:
            print("Error al agregar el libro:", e)

    def listar_libros(self):

        print("\nLista de libros\n")

        try:
            with Session() as session:

                libros = session.query(Libro).all()

                if not libros:
                    print("No hay libros registrados.")

                for libro in libros:
                    print("ID:", libro.id)
                    print("Título:", libro.titulo)
                    print("Autor:", libro.autor)
                    print("Género:", libro.genero)
                    print("Estado:", libro.estado)
                    print("---------------------------------------")

        except SQLAlchemyError as e:
            print("Error al listar los libros:", e)

    def buscar_libros(self, termino):

        print("\nResultados\n")

        try:
            with Session() as session:

                clave = "%" + termino + "%"

                libros = session.query(Libro).filter(
                    or_(
                        Libro.titulo.like(clave),
                        Libro.autor.like(clave),
                        Libro.genero.like(clave)
                    )
                ).all()

                if not libros:
                    print("No se encontraron libros.")

                for libro in libros:
                    print("ID:", libro.id)
                    print("Título:", libro.titulo)
                    print("Autor:", libro.autor)
                    print("Género:", libro.genero)
                    print("Estado:", libro.estado)
                    print("---------------------------------------")

        except SQLAlchemyError as e:
            print("Error al buscar libros:", e)

    def obtener_libro(self, id_libro):

        try:
            with Session() as session:

                libro = session.get(Libro, id_libro)

                if libro is None:
                    return None

                return (
                    libro.id,
                    libro.titulo,
                    libro.autor,
                    libro.genero,
                    libro.estado
                )

        except SQLAlchemyError as e:
            print("Error al obtener el libro:", e)
            return None

    def actualizar_libro(self, id_libro, titulo, autor, genero, estado):

        try:
            with Session() as session:

                libro = session.get(Libro, id_libro)

                if libro is None:
                    print("No existe un libro con ese ID.")
                    return

                libro.titulo = titulo
                libro.autor = autor
                libro.genero = genero
                libro.estado = estado

                session.commit()

                print("Libro actualizado correctamente.")

        except SQLAlchemyError as e:
            print("Error al actualizar el libro:", e)

    def eliminar_libro(self, id_libro):

        try:
            with Session() as session:

                libro = session.get(Libro, id_libro)

                if libro is None:
                    print("No existe un libro con ese ID.")
                    return

                session.delete(libro)
                session.commit()

                print("Libro eliminado correctamente.")

        except SQLAlchemyError as e:
            print("Error al eliminar el libro:", e)

    def cerrar(self):
        engine.dispose()


def mostrar_menu():

    print("\nBiblioteca")
    print("1. Agregar nuevo libro")
    print("2. Actualizar información de un libro")
    print("3. Eliminar libro")
    print("4. Ver listado de libros")
    print("5. Buscar libros")
    print("6. Salir")


def agregar_libro(biblioteca):

    print("\nDatos del libro que desea agregar")

    titulo = input("Título: ").strip()
    autor = input("Autor: ").strip()
    genero = input("Género: ").strip()

    print("\nEstado de lectura:")
    print("1. Leído")
    print("2. No leído")

    opcion = input("Seleccione una opción: ").strip()

    if opcion == "1":
        estado = "leído"

    elif opcion == "2":
        estado = "no leído"

    else:
        print("Opción de estado inválida.")
        return

    if titulo == "" or autor == "" or genero == "":
        print("Todos los campos son obligatorios.")
        return

    biblioteca.agregar_libro(titulo, autor, genero, estado)


def actualizar_libro(biblioteca):

    print("\nActualizar libro")

    try:
        id_libro = int(input("ID del libro: "))

    except ValueError:
        print("El ID debe ser un número.")
        return

    libro = biblioteca.obtener_libro(id_libro)

    if libro is None:
        print("No existe ese libro.")
        return

    print("\nDatos actuales:")
    print("Título:", libro[1])
    print("Autor:", libro[2])
    print("Género:", libro[3])
    print("Estado:", libro[4])

    print("\nPresione ENTER para mantener el dato actual.")

    titulo = input("Nuevo título: ").strip()
    autor = input("Nuevo autor: ").strip()
    genero = input("Nuevo género: ").strip()

    print("\nEstado:")
    print("1. Leído")
    print("2. No leído")

    opcion = input("Nuevo estado: ").strip()

    if titulo == "":
        titulo = libro[1]

    if autor == "":
        autor = libro[2]

    if genero == "":
        genero = libro[3]

    if opcion == "1":
        estado = "leído"

    elif opcion == "2":
        estado = "no leído"

    elif opcion == "":
        estado = libro[4]

    else:
        print("Opción de estado inválida.")
        return

    biblioteca.actualizar_libro(
        id_libro, titulo, autor, genero, estado
    )


def eliminar_libro(biblioteca):

    print("\nEliminar libro")

    try:
        id_libro = int(input("ID del libro: "))

    except ValueError:
        print("El ID debe ser un número.")
        return

    libro = biblioteca.obtener_libro(id_libro)

    if libro is None:
        print("No existe un libro con ese ID.")
        return

    print("\nLibro seleccionado:", libro[1])

    confirmacion = input(
        "¿Está seguro de eliminarlo? (s/n): "
    ).lower()

    if confirmacion == "s":
        biblioteca.eliminar_libro(id_libro)

    else:
        print("No se eliminó el libro.")


def buscar_libros(biblioteca):

    print("\nBuscar libros")

    termino = input(
        "Ingrese título, autor o género: "
    ).strip()

    if termino == "":
        print("Debe ingresar un término de búsqueda.")
        return

    biblioteca.buscar_libros(termino)


def main():

    biblioteca = None

    try:
        # Comprobar conexión con MariaDB
        with engine.connect():
            print("Conexión con MariaDB establecida.")

        biblioteca = Biblioteca()

        while True:

            mostrar_menu()

            opcion = input(
                "Seleccione una opción: "
            ).strip()

            if opcion == "1":
                agregar_libro(biblioteca)

            elif opcion == "2":
                actualizar_libro(biblioteca)

            elif opcion == "3":
                eliminar_libro(biblioteca)

            elif opcion == "4":
                biblioteca.listar_libros()

            elif opcion == "5":
                buscar_libros(biblioteca)

            elif opcion == "6":
                print("\nAdiós.")
                break

            else:
                print("Opción inválida.")

    except KeyboardInterrupt:
        print("\nPrograma interrumpido.")

    except SQLAlchemyError as e:
        print("\nError de conexión con MariaDB:", e)

    finally:
        if biblioteca is not None:
            biblioteca.cerrar()
        else:
            engine.dispose()

        print("Conexión con la base de datos cerrada.")


if __name__ == "__main__":
    main()
