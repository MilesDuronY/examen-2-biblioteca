from abc import ABC, abstractmethod


class CanalNotificacion(ABC):
    @abstractmethod
    def enviar(self, destinatario: str, mensaje: str) -> None:
        pass


class CorreoBiblioteca(CanalNotificacion):
    def enviar(self, destinatario: str, mensaje: str) -> None:
        print(f"[CORREO] Aviso enviado a {destinatario}: {mensaje}")


class WhatsAppLegacy:
    def send_message(self, phone: str, content: str) -> None:
        print(f"[WHATSAPP LEGACY] Aviso enviado al numero {phone}: {content}")


class WhatsAppAdapter(CanalNotificacion):
    def __init__(self, servicio_legacy: WhatsAppLegacy) -> None:
        self.servicio_legacy = servicio_legacy

    def enviar(self, destinatario: str, mensaje: str) -> None:
        # TODO: adaptar la interfaz esperada al servicio legacy.
        raise NotImplementedError("Checkpoint 1: implementa el adapter para WhatsApp.")


class FabricaCanales:
    @staticmethod
    def crear_canal(tipo: str) -> CanalNotificacion:
        # TODO: regresar CorreoBiblioteca o WhatsAppAdapter segun el tipo recibido.
        raise NotImplementedError("Checkpoint 2: implementa la fabrica de canales.")


class ObservadorColeccion(ABC):
    @abstractmethod
    def actualizar(self, mensaje: str) -> None:
        pass


class LectorSuscrito(ObservadorColeccion):
    def __init__(
        self,
        nombre: str,
        contacto: str,
        canal: CanalNotificacion,
        activo: bool = True,
    ) -> None:
        self.nombre = nombre
        self.contacto = contacto
        self.canal = canal
        self.activo = activo

    def actualizar(self, mensaje: str) -> None:
        if self.activo:
            self.canal.enviar(self.contacto, f"{self.nombre}, {mensaje}")


class ElementoColeccion(ABC):
    @abstractmethod
    def mostrar(self, nivel: int = 0) -> None:
        pass

    @abstractmethod
    def contar_elementos(self) -> int:
        pass

    @abstractmethod
    def calcular_tiempo_lectura(self) -> int:
        pass


class RecursoDigital(ElementoColeccion):
    def __init__(self, titulo: str, minutos_lectura: int) -> None:
        self.titulo = titulo
        self.minutos_lectura = minutos_lectura

    def mostrar(self, nivel: int = 0) -> None:
        print(
            f"{'  ' * nivel}- Recurso digital: {self.titulo} "
            f"({self.minutos_lectura} min)",
        )

    def contar_elementos(self) -> int:
        return 1

    def calcular_tiempo_lectura(self) -> int:
        return self.minutos_lectura


class SeccionColeccion(ElementoColeccion):
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre
        self.elementos: list[ElementoColeccion] = []
        self.observadores: list[ObservadorColeccion] = []

    def agregar(self, elemento: ElementoColeccion) -> None:
        self.elementos.append(elemento)

    def agregar_observador(self, observador: ObservadorColeccion) -> None:
        # TODO: registrar observadores sin duplicarlos.
        raise NotImplementedError("Checkpoint 3: registra al observador.")

    def remover_observador(self, observador: ObservadorColeccion) -> None:
        # TODO: eliminar al observador si ya estaba registrado.
        raise NotImplementedError("Checkpoint 3: elimina al observador.")

    def notificar(self, mensaje: str) -> None:
        # TODO: recorrer la lista y avisar a todos.
        raise NotImplementedError("Checkpoint 3: notifica el mensaje a todos.")

    def mostrar(self, nivel: int = 0) -> None:
        print(f"{'  ' * nivel}- Seccion: {self.nombre}")
        for elemento in self.elementos:
            elemento.mostrar(nivel + 1)

    def contar_elementos(self) -> int:
        # TODO: contar recursivamente todos los elementos de la coleccion.
        raise NotImplementedError("Checkpoint 4: cuenta todos los elementos de la coleccion.")

    def calcular_tiempo_lectura(self) -> int:
        # TODO: sumar recursivamente el tiempo de lectura de todo el arbol.
        raise NotImplementedError("Checkpoint 4: suma el tiempo de lectura total.")


class CatalogoDigital:
    def registrar_seccion(self, seccion: SeccionColeccion) -> None:
        print(f"Registrando la seccion '{seccion.nombre}' en el catalogo digital...")


class RegistroLanzamientos:
    def guardar_evento(self, evento: str) -> None:
        print(f"[REGISTRO] {evento}")


class LanzamientoColeccionFacade:
    def __init__(
        self,
        catalogo: CatalogoDigital,
        registro: RegistroLanzamientos,
    ) -> None:
        self.catalogo = catalogo
        self.registro = registro

    def lanzar(self, seccion: SeccionColeccion) -> None:
        # TODO: validar, mostrar estructura, registrar, guardar evento y notificar.
        raise NotImplementedError("Checkpoint 5: completa la fachada de lanzamiento.")


def construir_coleccion_demo() -> SeccionColeccion:
    coleccion_principal = SeccionColeccion("Coleccion intensiva de patrones")
    seccion_fundamentos = SeccionColeccion("Fundamentos")
    seccion_guias = SeccionColeccion("Guias comentadas")
    seccion_laboratorio = SeccionColeccion("Laboratorio aplicado")

    seccion_fundamentos.agregar(RecursoDigital("Resumen de interfaces", 15))
    seccion_guias.agregar(RecursoDigital("Mapa de decisiones para factory", 20))
    seccion_guias.agregar(RecursoDigital("Lectura de adapter y facade", 25))
    seccion_fundamentos.agregar(seccion_guias)

    seccion_laboratorio.agregar(RecursoDigital("Caso de composite", 30))
    seccion_laboratorio.agregar(RecursoDigital("Caso de observer", 25))
    seccion_laboratorio.agregar(RecursoDigital("Reto integrador final", 35))

    coleccion_principal.agregar(seccion_fundamentos)
    coleccion_principal.agregar(seccion_laboratorio)

    return coleccion_principal


def main() -> None:
    coleccion = construir_coleccion_demo()

    canal_correo = FabricaCanales.crear_canal("correo")
    canal_whatsapp = FabricaCanales.crear_canal("whatsapp")

    carla = LectorSuscrito("Carla", "carla@biblioteca.org", canal_correo)
    diego = LectorSuscrito("Diego", "+5215511122233", canal_whatsapp)
    invitada = LectorSuscrito("Sofia", "sofia@biblioteca.org", canal_correo, activo=False)

    coleccion.agregar_observador(carla)
    coleccion.agregar_observador(diego)
    coleccion.agregar_observador(invitada)
    coleccion.remover_observador(invitada)

    lanzador = LanzamientoColeccionFacade(
        catalogo=CatalogoDigital(),
        registro=RegistroLanzamientos(),
    )
    lanzador.lanzar(coleccion)


if __name__ == "__main__":
    main()
