import sys
import serial
from protocol import build_packet, CMD_ARM

MOCK_PORT = 'socket://localhost:5000'
BAUD_RATE = 115200


def send_raw(ser, paket):
    ser.write(paket)
    print("Giden:", paket.hex(' '))
    print("Cevap:", ser.readline().decode(errors='replace').strip())


def tamper(ser):
    paket = bytearray(build_packet(1, CMD_ARM))
    paket[6] ^= 0x03
    send_raw(ser, bytes(paket))


def replay(ser):
    paket = build_packet(5, CMD_ARM)
    send_raw(ser, paket)
    send_raw(ser, paket)


def main():
    port = sys.argv[1] if len(sys.argv) > 1 else MOCK_PORT

    try:
        ser = serial.serial_for_url(port, BAUD_RATE, timeout=1)
    except serial.SerialException as hata:
        print(f"Hata: {port} açılamadı. {hata}")
        return

    print("--- Tampering")
    tamper(ser)
    print("--- Replay")
    replay(ser)

    ser.close()


if __name__ == "__main__":
    main()