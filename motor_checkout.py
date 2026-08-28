# Motor de Checkout
# Cotizador de mascarillas lavables con reglas de envio segun subtotal y comuna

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

#==================Seccion precio ajustable==================
precio_mascarilla = 500

encabezado(
    titulo="M O T O R   D E   C H E C K O U T",
    subtitulo="Cotizador de mascarillas lavables con despacho",
    prefijo_id="MC"
)

print(f"  {AMBAR}▍{RESET} {BOLD}Producto{RESET}")
print(f"    {DIM}Mascarilla lavable{RESET}  {DIM}···········{RESET}  $ {precio_mascarilla} c/u")
print()

#==================Seccion input cantidad==================
print(f"  {AMBAR}▍{RESET} {BOLD}Pedido{RESET}")
try:
    cantidad = int(input(f"    {CIAN}①{RESET}  Cantidad de mascarillas ➜  "))
    if cantidad < 0:
        print(f"      {AMBAR}Cantidad invalida, se registra como 0.{RESET}")
        cantidad = 0
except ValueError:
    print(f"      {AMBAR}Entrada invalida, se registra como 0.{RESET}")
    cantidad = 0

subtotal = precio_mascarilla * cantidad

#==================Seccion input zona de entrega==================
print()
print(f"  {AMBAR}▍{RESET} {BOLD}Zona de entrega{RESET}")
print(f"    {CIAN}1{RESET}) Misma comuna")
print(f"    {CIAN}2{RESET}) Comuna aledaña")
print(f"    {CIAN}3{RESET}) Otra comuna")
zona = input(f"    {CIAN}②{RESET}  Seleccione opcion ➜  ")

#==================Seccion calculo de envio segun reglas==================
envio_gratis = subtotal > 15000

if envio_gratis:
    envio = 0
elif zona == "1":
    envio = 1000
elif zona == "2":
    envio = 2000
elif zona == "3":
    envio = 3000
else:
    print(f"      {AMBAR}Opcion de zona invalida, se aplica envio de otra comuna.{RESET}")
    envio = 3000

#==================Seccion calculo IVA y total==================
iva = subtotal * 0.19
total = subtotal + iva + envio

print()
spinner("Calculando desglose de la transaccion")
print()

#==================Seccion output desglose de la transaccion==================
abrir_caja("DESGLOSE DE LA TRANSACCION")
linea_columnas(f"Mascarillas x {cantidad}", f"$ {subtotal:.0f}", anchos=[30, 20])
linea_columnas("IVA (19%)", f"$ {iva:.0f}", anchos=[30, 20])
divisoria()
if envio_gratis:
    linea_columnas(f"{VERDE}Costo de despacho{RESET}", f"{VERDE}GRATIS{RESET}", anchos=[30, 20])
else:
    linea_columnas("Costo de despacho", f"$ {envio:.0f}", anchos=[30, 20])
divisoria()
linea_columnas(f"{VERDE}{BOLD}TOTAL A PAGAR{RESET}", f"{VERDE}{BOLD}$ {total:.0f}{RESET}", anchos=[30, 20])
cerrar_caja()

if envio_gratis:
    pie("★ Envio GRATIS por compra sobre $15.000")
else:
    pie("Gracias por su compra")