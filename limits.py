import csv
from pathlib import Path
from errors import LimitExceededError

DATA = Path(__file__).with_name('hotel.txt')

def load_rooms(path=DATA):
    with open(path, newline='', encoding='utf-8') as file:
        return {r['room']: {'limit': int(r['limit']), 'guests': int(r['guests'])}
                for r in csv.DictReader(file)}

def save_rooms(rooms, path=DATA):
    with open(path, 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['room', 'limit', 'guests'])
        for number, room in rooms.items():
            writer.writerow([number, room['limit'], room['guests']])

def status(room):
    percent = 100 * room['guests'] / room['limit']
    return 'LIMIT REACHED' if percent >= 100 else 'WARNING: Near limit' if percent >= 80 else 'Normal'

def check_in(room, count):
    if count <= 0:
        raise ValueError('Guest count must be positive.')
    proposed = room['guests'] + count
    # The assignment explicitly raises an error at 100%, so equality is blocked.
    if proposed >= room['limit']:
        raise LimitExceededError('Check-in blocked: occupancy would reach or exceed 100%.')
    room['guests'] = proposed
    return status(room)

def check_out(room, count):
    if count <= 0 or count > room['guests']:
        raise ValueError('Enter a positive count not exceeding current guests.')
    room['guests'] -= count
    return status(room)

def set_limit(room, limit):
    if limit <= 0 or limit <= room['guests']:
        raise ValueError('Limit must be positive and greater than current guests.')
    room['limit'] = limit
    return status(room)
