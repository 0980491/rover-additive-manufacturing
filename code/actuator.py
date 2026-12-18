#!/usr/bin/env python3
"""Control del actuador lineal NEMA17 + husillo T8 (CNC Shield + A4988).

El Arduino corre un sketch propio que habla en milimetros por serial a
115200 baud. Protocolo (una linea por comando, respuesta en texto):

    +N   mover N mm adelante      s   parar
    -N   mover N mm atras         p   ver posicion en mm
                                  h   volver a cero (home)

Uso:
    python actuator.py            # consola interactiva
    python actuator.py +10        # un solo comando y salir
    python actuator.py p
"""

import argparse
import sys
import time

import serial

PORT = "/dev/ttyUSB0"
BAUD = 115200

# mm/s aproximados del actuador; sirve para estimar cuanto esperar un
# movimiento antes de dar timeout. Ajustar si el sketch va mas rapido/lento.
SPEED_MM_S = 2.0


class Actuator:
    def __init__(self, port=PORT, baud=BAUD, reset=True, verbose=True):
        self.verbose = verbose
        self.ser = serial.Serial(port, baud, timeout=0.2)
        if reset:
            # El pulso de DTR reinicia el Arduino: arranca limpio en 0.00 mm.
            self.ser.dtr = False
            time.sleep(0.1)
            self.ser.reset_input_buffer()
            self.ser.dtr = True
            time.sleep(2.0)
        banner = self._drain(1.0)
        if self.verbose and banner:
            print(banner.rstrip())

    # -- bajo nivel ------------------------------------------------------
    def _drain(self, quiet_for=0.4, timeout=5.0):
        """Lee hasta que el Arduino lleve `quiet_for` segundos sin hablar."""
        out = []
        deadline = time.time() + timeout
        last = time.time()
        while time.time() < deadline:
            chunk = self.ser.read(256)
            if chunk:
                out.append(chunk.decode(errors="replace"))
                last = time.time()
            elif time.time() - last > quiet_for:
                break
        return "".join(out)

    def send(self, cmd, timeout=5.0):
        """Manda un comando crudo y devuelve la respuesta completa."""
        self.ser.reset_input_buffer()
        self.ser.write((cmd.strip() + "\n").encode())
        self.ser.flush()
        return self._drain(timeout=timeout).strip()

    # -- alto nivel ------------------------------------------------------
    def move(self, mm, wait=True):
        """Mueve `mm` milimetros (positivo adelante, negativo atras).

        El sketch es no bloqueante: contesta "Moviendo..." al instante y
        sigue girando en su loop(). Si cerramos el puerto en ese momento
        el Arduino se reinicia y el movimiento se corta a la mitad, asi
        que por defecto esperamos a que la posicion deje de cambiar.
        """
        resp = self.send(f"{mm:+g}")
        if wait:
            self.wait_until_idle(expected_mm=abs(mm))
        return resp

    def wait_until_idle(self, expected_mm=0.0, poll=0.25, settle=3):
        """Sondea la posicion hasta que deje de cambiar `settle` veces."""
        timeout = time.time() + expected_mm / SPEED_MM_S + 15.0
        last, stable = None, 0
        while time.time() < timeout:
            time.sleep(poll)
            pos = self.position()
            if pos is None:
                continue
            if pos == last:
                stable += 1
                if stable >= settle:
                    return pos
            else:
                stable = 0
            last = pos
        return last

    def stop(self):
        return self.send("s")

    def home(self, timeout=60.0):
        return self.send("h", timeout=timeout)

    def position(self):
        """Posicion en mm como float, o None si no se pudo leer."""
        resp = self.send("p")
        for token in resp.replace(":", " ").split():
            try:
                return float(token)
            except ValueError:
                continue
        return None

    def close(self, keep_alive=True):
        """Cierra el puerto. Con keep_alive desactiva HUPCL para que el
        Arduino NO se reinicie al soltar el fd y conserve su posicion."""
        if keep_alive:
            try:
                import termios
                attrs = termios.tcgetattr(self.ser.fd)
                attrs[2] &= ~termios.HUPCL  # cflag
                termios.tcsetattr(self.ser.fd, termios.TCSANOW, attrs)
            except Exception:
                pass
        self.ser.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()


def repl(act):
    print("\nEscribe un comando (+10, -5.5, p, s, h) o 'q' para salir.")
    while True:
        try:
            line = input("actuador> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not line:
            continue
        if line in ("q", "quit", "exit"):
            break
        try:
            mm = float(line)
        except ValueError:
            print(act.send(line))
        else:
            print(act.move(mm))
            print(f"Posicion final: {act.position()} mm")


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", nargs="?", help="comando suelto (+10, -5, p, s, h)")
    ap.add_argument("--port", default=PORT)
    ap.add_argument("--baud", type=int, default=BAUD)
    ap.add_argument("--no-reset", action="store_true",
                    help="no reiniciar el Arduino al abrir (conserva la posicion)")
    args = ap.parse_args()

    try:
        act = Actuator(args.port, args.baud, reset=not args.no_reset)
    except serial.SerialException as e:
        sys.exit(f"No se pudo abrir {args.port}: {e}")

    with act:
        if args.cmd:
            try:
                mm = float(args.cmd)
            except ValueError:
                print(act.send(args.cmd))
            else:
                print(act.move(mm))
                print(f"Posicion final: {act.position()} mm")
        else:
            repl(act)


if __name__ == "__main__":
    main()
