#include "packet_parser.h"

#include <string.h>

void parser_init(PacketParser_t *p)
{
	p->state = PARSER_WAIT_HEADER_1;
	p->index = 0;
}

bool parser_feed(PacketParser_t *p, uint8_t byte, TelemetryPacket_t *out_pkt)
{
	switch(p->state)
	{
	case PARSER_WAIT_HEADER_1:
		if(byte == 0xAA)
		{
			p->buffer[0] = byte;
			p->index = 1;
			p->state = PARSER_WAIT_HEADER_2;
		}
		break;
	case PARSER_WAIT_HEADER_2:
		if(byte == 0x55)
		{
			p->buffer[1] = byte;
			p->index = 2;
			p->state = PARSER_COLLECT_DATA;
		}
		else if(byte == 0xAA)
		{
			p->state = PARSER_WAIT_HEADER_2;
		}
		else
		{
			p->state = PARSER_WAIT_HEADER_1;
			p->index = 0;
		}
		break;
	case PARSER_COLLECT_DATA:
		p->buffer[p->index++] = byte;

		if(p->index == sizeof(TelemetryPacket_t))
		{
			memcpy(out_pkt, p->buffer, sizeof(TelemetryPacket_t));
			p->state = PARSER_WAIT_HEADER_1;
			p->index = 0;
			return true;
		}
		break;
	default:
		p->state = PARSER_WAIT_HEADER_1;
		p->index = 0;
		break;
	}

	return false;
}
