import sys
import serial
from protocol import build_packet, CMD_ARM, CMD_DISARM

MOCK_PORT = 'socket://localhost:5000'
BAUD_RATE = 115200

KOMUTLAR = {"arm": CMD_ARM, "disarm": CMD_DISARM}


def send_command(ser, seq, cmd_id):
    paket = build_packet(seq, cmd_id)
    ser.write(paket)
    print(f"Gönderilen paket ({len(paket)} bayt): {paket.hex(' ')}")


def read_response(ser):
    cevap = ser.readline()
    if cevap:
        print("Gelen cevap:", cevap.decode(errors='replace').strip())
    else:
        print("Cevap gelmedi.")


def main():
    port = sys.argv[1] if len(sys.argv) > 1 else MOCK_PORT

    try:
        ser = serial.serial_for_url(port, BAUD_RATE, timeout=1)
    except serial.SerialException as hata:
        print(f"Hata: {port} açılamadı. {hata}")
        return

    print(f"{port} bağlantısı açıldı. Komutlar: arm, disarm, q")
    seq = 1
    try:
        while True:
            komut = input("> ").strip().lower()
            if komut == "q":
                break
            if komut not in KOMUTLAR:
                print("Bilinmeyen komut")
                continue

            send_command(ser, seq, KOMUTLAR[komut])
            read_response(ser)
            seq += 1
    except serial.SerialException as hata:
        print(f"Bağlantı koptu: {hata}")
    except (KeyboardInterrupt, EOFError):
        print()
    finally:
        ser.close()


if __name__ == "__main__":
    main()
