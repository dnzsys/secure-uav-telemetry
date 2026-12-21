import socket
from protocol import parse_packet, HEADER, PACKET_SIZE, CMD_ARM, CMD_DISARM

HOST = 'localhost'
PORT = 5000

CEVAPLAR = {CMD_ARM: "ACK: ARMED", CMD_DISARM: "ACK: DISARMED"}


def paketi_isle(paket):
    try:
        seq, cmd_id, payload = parse_packet(paket)
    except ValueError as hata:
        return f"ERR: {hata}"

    print(f"seq={seq} cmd={cmd_id} payload={payload}")
    return CEVAPLAR.get(cmd_id, "ERR: UNKNOWN CMD")


def baglantiyi_dinle(conn):
    buffer = b''
    while True:
        try:
            gelen = conn.recv(256)
        except socket.timeout:
            continue
        if not gelen:
            return
        buffer += gelen

        while len(buffer) >= PACKET_SIZE:
            if buffer[:2] != HEADER:
                buffer = buffer[1:]
                continue

            cevap = paketi_isle(buffer[:PACKET_SIZE])
            print(cevap)
            conn.sendall((cevap + "\r\n").encode())

            if cevap == "ERR: CRC":
                buffer = buffer[1:]
            else:
                buffer = buffer[PACKET_SIZE:]


def main():
    server = socket.create_server((HOST, PORT))
    server.settimeout(1)
    print(f"Mock alıcı {HOST}:{PORT} üzerinde bekliyor (çıkış: Ctrl+C)")

    try:
        while True:
            try:
                conn, _ = server.accept()
            except socket.timeout:
                continue
            print("GCS bağlandı")
            conn.settimeout(1)
            try:
                baglantiyi_dinle(conn)
            except ConnectionError:
                pass
            conn.close()
            print("GCS ayrıldı")
    except KeyboardInterrupt:
        print("Kapatılıyor")
    finally:
        server.close()


if __name__ == "__main__":
    main()
