#ifndef RING_BUFFER_H
#define RING_BUFFER_H

#include <stdint.h>
#include <stdbool.h>

#define RB_SIZE 128

typedef struct
{
	uint8_t buffer[RB_SIZE];
	volatile uint16_t head;
	volatile uint16_t tail;
} RingBuffer_t;

void rb_init(RingBuffer_t *rb);
bool rb_is_empty(const RingBuffer_t *rb);
bool rb_push(RingBuffer_t *rb, uint8_t data);
bool rb_pop(RingBuffer_t *rb, uint8_t *out_data);

#endif
