# Reportes Tabulares
# Calcula la tabla de multiplicar del 1 al 10 de un numero validado

#==================Seccion utilidades visuales (integradas, sin dependencias externas)==================
import re
import time
import random
from datetime import datetime

#==================Seccion colores y estilos ANSI (sin librerias externas)==================
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
ITALIC = "\033[3m"

AZUL = "\033[38;5;39m"
CIAN = "\033[38;5;51m"
VERDE = "\033[38;5;46m"
AMBAR = "\033[38;5;220m"
ROJO = "\033[38;5;196m"
GRIS = "\033[38;5;244m"

ANCHO_CAJA = 54

_ANSI_RE = re.compile(r"\033\[[0-9;]*m")


def _largo_visible(texto):
    """Calcula el largo real del texto en pantalla, ignorando codigos ANSI."""
    return len(_ANSI_RE.sub("", texto))


def limpiar_pantalla():
    print("\033[2J\033[H", end="")


def spinner(mensaje, vueltas=12):
    """Spinner giratorio con caracteres Unicode braille (ancho simple)."""
    frames = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
    for i in range(vueltas):
        frame = frames[i % len(frames)]
        print(f"\r{CIAN}{frame}{RESET} {GRIS}{mensaje}...{RESET}", end="", flush=True)
        time.sleep(0.04)
    print(f"\r{VERDE}✓{RESET} {mensaje}... {VERDE}completado{RESET}" + " " * 12)


def encabezado(titulo, subtitulo="", prefijo_id="SES", color=AZUL):
    """Encabezado tipo dashboard con caja doble, ID de sesion y timestamp."""
    limpiar_pantalla()
    id_sesion = f"{prefijo_id}-{random.randint(1000, 9999)}"
    marca_tiempo = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    ancho_interior = ANCHO_CAJA - 2
    print(f"{color}{BOLD}")
    print("╔" + "═" * ancho_interior + "╗")
    print("║" + " " * ancho_interior + "║")
    print("║" + titulo.center(ancho_interior) + "║")
    print("║" + " " * ancho_interior + "║")
    print("╚" + "═" * ancho_interior + "╝")
    print(RESET)
    print(f"  {GRIS}ID: {id_sesion}   |   {marca_tiempo}{RESET}")
    if subtitulo:
        print(f"  {DIM}{ITALIC}{subtitulo}{RESET}")
    print()


def abrir_caja(titulo, color=CIAN, ancho=ANCHO_CAJA):
    print(f"{color}╭{'─' * (ancho - 2)}╮{RESET}")
    interior = ancho - 2
    print(f"{color}│{RESET}{BOLD}{titulo.center(interior)}{RESET}{color}│{RESET}")
    print(f"{color}├{'─' * interior}┤{RESET}")


def cerrar_caja(color=CIAN, ancho=ANCHO_CAJA):
    print(f"{color}╰{'─' * (ancho - 2)}╯{RESET}")


def divisoria(color=CIAN, ancho=ANCHO_CAJA):
    print(f"{color}├{'─' * (ancho - 2)}┤{RESET}")


def linea(texto="", color=CIAN, ancho=ANCHO_CAJA):
    """Imprime una fila dentro de la caja, con padding calculado sobre el
    largo visible del texto (ignora los codigos de color ANSI)."""
    espacio_disponible = ancho - 4
    largo_actual = _largo_visible(texto)
    relleno = max(0, espacio_disponible - largo_actual)
    print(f"{color}│{RESET} {texto}{' ' * relleno} {color}│{RESET}")


def linea_columnas(*celdas, anchos, color=CIAN, ancho=ANCHO_CAJA):
    """Imprime una fila dentro de la caja con varias columnas alineadas.
    'celdas' son los textos (pueden traer color ANSI); 'anchos' es la
    lista de anchos visibles para cada celda, alineados a la izquierda."""
    contenido = ""
    for celda, w in zip(celdas, anchos):
        largo_actual = _largo_visible(celda)
        relleno = max(0, w - largo_actual)
        contenido += celda + " " * relleno
    linea(contenido, color=color, ancho=ancho)


def error(mensaje, detalle=""):
    print()
    print(f"  {ROJO}{BOLD}✗ ERROR{RESET}  {ROJO}{mensaje}{RESET}")
    if detalle:
        print(f"  {GRIS}{detalle}{RESET}")
    print()


def pie(mensaje, color=VERDE):
    """Linea final de cierre, fuera de la caja."""
    print(f"  {color}{mensaje}{RESET}\n")

#==================Seccion encabezado==================
encabezado(
    titulo="R E P O R T E   T A B U L A R",
    subtitulo="Tabla de multiplicar formateada tipo reporte financiero",
    prefijo_id="RT"
)

#==================Seccion input numero entero==================
try:
    print(f"  {AMBAR}▍{RESET} {BOLD}Parametro de entrada{RESET}")
    numero = int(input(f"    {CIAN}①{RESET}  Numero entero positivo ➜  "))

    #==================Seccion output + logica if ==================
    if numero <= 0:
        error("El numero debe ser mayor a cero.", "Vuelva a ejecutar el script con un valor valido.")
    else:
        print()
        spinner("Calculando tabla de multiplicar")
        print()

        abrir_caja(f"TABLA DEL {numero}")
        linea_columnas(
            f"{CIAN}Factor{RESET}", f"{CIAN}Operacion{RESET}", f"{CIAN}Resultado{RESET}",
            anchos=[10, 22, 18]
        )
        divisoria()
        for i in range(1, 11):
            resultado = numero * i
            linea_columnas(
                f"{i:>2}", f"{numero} {DIM}x{RESET} {i}", f"{VERDE}{BOLD}{resultado}{RESET}",
                anchos=[10, 22, 18]
            )
        cerrar_caja()
        print()

except ValueError:
    error("Debe ingresar un numero entero.", "Verifique el dato e intente nuevamente.")