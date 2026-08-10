
import argparse
import asyncio
import logging
import os
from typing import Dict, List

from event_processor import EventProcessor
from stream_manager import StreamManager

logging.basicConfig(level=logging.INFO)

def parse_args() -> Dict[str, str]:
    parser = argparse.ArgumentParser(description='Distributed Async Event Processor and Stream Manager')
    parser.add_argument('--stream-name', type=str, required=True, help='Name of the stream')
    parser.add_argument('--event-type', type=str, required=True, help='Type of event to process')
    parser.add_argument('--num-workers', type=int, default=5, help='Number of worker processes')
    parser.add_argument('--log-level', type=str, default='INFO', help='Log level')
    return vars(parser.parse_args())

async def main() -> None:
    args = parse_args()
    logging.getLogger().setLevel(getattr(logging, args['log_level']))

    stream_manager = StreamManager(args['stream_name'])
    event_processor = EventProcessor(args['event_type'], args['num_workers'])

    await stream_manager.start()
    await event_processor.start()

    while True:
        try:
            events = await stream_manager.get_events()
            await event_processor.process_events(events)
        except asyncio.CancelledError:
            break
        except Exception as e:
            logging.error(f'Error processing events: {e}')

async def shutdown() -> None:
    logging.info('Shutting down...')

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        asyncio.run(shutdown())
    