#ifndef PROTOCOL_H
#define PROTOCOL_H

#include <stdint.h>

#define PACKET_HEADER_0  0xAA
#define PACKET_HEADER_1  0x55
#define PAYLOAD_MAX_LEN  14

/* Şifrelenecek 16 baytlık iç yapı */
typedef struct __attribute__((packed)) {
    uint8_t cmd_id;                    // 0x01: ARM, 0x02: DISARM vb.
    uint8_t payload_len;               // 0 - 14 arası geçerli veri uzunluğu
    uint8_t payload[PAYLOAD_MAX_LEN];  // Kullanılmayan baytlar
} CommandPayload_t;

/* UART üzerinden giden tam çerçeve (26 bayt) */
typedef struct __attribute__((packed)) {
    uint8_t  header[2];
    uint32_t seq_num;
    uint8_t  data[16];                 // Şifresizken CommandPayload_t olarak cast edilir
    uint32_t integrity;                // CRC32
} TelemetryPacket_t;

#endif
