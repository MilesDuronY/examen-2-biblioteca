import io
import sys
from contextlib import redirect_stdout
from pathlib import Path

import pytest

sys.path.append(str(Path(__file__).resolve().parent))

import biblioteca_digital_base as modulo


class WhatsAppLegacyDoble:
    def __init__(self) -> None:
        self.destinatario = ""
        self.mensaje = ""

    def send_message(self, phone: str, content: str) -> None:
        self.destinatario = phone
        self.mensaje = content


def test_whatsapp_adapter_traduce_la_llamada_al_servicio_legacy() -> None:
    legacy = WhatsAppLegacyDoble()
    adapter = modulo.WhatsAppAdapter(legacy)

    adapter.enviar("+5215550000000", "Coleccion disponible")

    assert legacy.destinatario == "+5215550000000"
    assert legacy.mensaje == "Coleccion disponible"


def test_factory_crea_canal_correo() -> None:
    canal = modulo.FabricaCanales.crear_canal("correo")
    assert isinstance(canal, modulo.CorreoBiblioteca)


def test_factory_crea_canal_whatsapp() -> None:
    canal = modulo.FabricaCanales.crear_canal("whatsapp")
    assert isinstance(canal, modulo.WhatsAppAdapter)


def test_factory_lanza_error_en_tipo_no_soportado() -> None:
    with pytest.raises(ValueError):
        modulo.FabricaCanales.crear_canal("sms")


def test_seccion_registra_sin_duplicar_y_permite_remover_observadores() -> None:
    seccion = modulo.SeccionColeccion("Coleccion")
    observador = modulo.LectorSuscrito(
        "Carla",
        "carla@biblioteca.org",
        modulo.CorreoBiblioteca(),
    )

    seccion.agregar_observador(observador)
    seccion.agregar_observador(observador)
    seccion.remover_observador(observador)

    assert len(seccion.observadores) == 0


def test_coleccion_demo_cuenta_elementos_y_tiempo_total() -> None:
    coleccion = modulo.construir_coleccion_demo()

    assert coleccion.contar_elementos() == 6
    assert coleccion.calcular_tiempo_lectura() == 150


def test_lanzamiento_lanza_error_si_no_hay_recursos() -> None:
    coleccion_vacia = modulo.SeccionColeccion("Vacia")
    lanzador = modulo.LanzamientoColeccionFacade(
        catalogo=modulo.CatalogoDigital(),
        registro=modulo.RegistroLanzamientos(),
    )

    with pytest.raises(ValueError):
        lanzador.lanzar(coleccion_vacia)


def test_lanzamiento_muestra_flujo_completo() -> None:
    coleccion = modulo.construir_coleccion_demo()
    coleccion.agregar_observador(
        modulo.LectorSuscrito(
            "Carla",
            "carla@biblioteca.org",
            modulo.CorreoBiblioteca(),
        ),
    )
    coleccion.agregar_observador(
        modulo.LectorSuscrito(
            "Diego",
            "+5215511122233",
            modulo.WhatsAppAdapter(modulo.WhatsAppLegacy()),
        ),
    )
    lanzador = modulo.LanzamientoColeccionFacade(
        catalogo=modulo.CatalogoDigital(),
        registro=modulo.RegistroLanzamientos(),
    )
    salida = io.StringIO()

    with redirect_stdout(salida):
        lanzador.lanzar(coleccion)

    texto = salida.getvalue()
    assert "Lanzando coleccion: Coleccion intensiva de patrones" in texto
    assert "- Seccion: Fundamentos" in texto
    assert "Registrando la seccion 'Coleccion intensiva de patrones'" in texto
    assert "6 recursos y 150 minutos" in texto
    assert "[CORREO]" in texto
    assert "[WHATSAPP LEGACY]" in texto
