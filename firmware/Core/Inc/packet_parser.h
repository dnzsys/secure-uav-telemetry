#ifndef PACKET_PARSER_H
#define PACKET_PARSER_H

#include <stdint.h>
#include <stdbool.h>

#include "protocol.h"

typedef enum {
    PARSER_WAIT_HEADER_1 = 0,
    PARSER_WAIT_HEADER_2,
    PARSER_COLLECT_DATA
} ParserState_t;

typedef struct
{
	ParserState_t state;
	uint8_t buffer[sizeof(TelemetryPacket_t)];
	uint8_t index;
} PacketParser_t;

void parser_init(PacketParser_t *p);
bool parser_feed(PacketParser_t *p, uint8_t byte, TelemetryPacket_t *out_pkt);

#endif
