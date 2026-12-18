#include "ring_buffer.h"

void rb_init(RingBuffer_t *rb)
{
	rb->head = 0;
	rb->tail = 0;
}

bool rb_is_empty(const RingBuffer_t *rb)
{
	return (rb->head == rb->tail);
}

bool rb_push(RingBuffer_t *rb, uint8_t data)
{
	uint16_t next_head = (rb->head + 1) & (RB_SIZE - 1);

	if(next_head == rb->tail) return false;

	rb->buffer[rb->head] = data;

	rb->head = next_head;
	return true;
}

bool rb_pop(RingBuffer_t *rb, uint8_t *out_data)
{
	if(rb_is_empty(rb)) return false;

	*out_data = rb->buffer[rb->tail];

	rb->tail = (rb->tail + 1) & (RB_SIZE - 1);
	return true;
}
