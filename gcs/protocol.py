import struct
import zlib

PACKET_FORMAT = "<2sI16sI"
PACKET_SIZE = struct.calcsize(PACKET_FORMAT)
HEADER = b'\xAA\x55'
PAYLOAD_MAX_LEN = 14

CMD_ARM = 0x01
CMD_DISARM = 0x02


def build_packet(seq, cmd_id, payload=b''):
    if len(payload) > PAYLOAD_MAX_LEN:
        raise ValueError("Payload en fazla 14 bayt olabilir")

    data = struct.pack("<BB14s", cmd_id, len(payload), payload)

    crc = zlib.crc32(struct.pack("<2sI16s", HEADER, seq, data))

    return struct.pack(PACKET_FORMAT, HEADER, seq, data, crc)


def parse_packet(paket):
    if len(paket) != PACKET_SIZE:
        raise ValueError("LEN")

    header, seq, data, crc = struct.unpack(PACKET_FORMAT, paket)

    if header != HEADER:
        raise ValueError("HEADER")
    if crc != zlib.crc32(paket[:22]):
        raise ValueError("CRC")

    cmd_id, payload_len, payload = struct.unpack("<BB14s", data)
    if payload_len > PAYLOAD_MAX_LEN:
        raise ValueError("PAYLOAD_LEN")

    return seq, cmd_id, payload[:payload_len]
