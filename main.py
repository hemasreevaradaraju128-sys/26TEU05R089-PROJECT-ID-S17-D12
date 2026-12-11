from limits import load_rooms, save_rooms, status, check_in, check_out, set_limit
from errors import LimitExceededError

def main():
    try:
        rooms = load_rooms()
    except (OSError, ValueError, KeyError) as error:
        print('Cannot load hotel data:', error)
        return
    while True:
        print('\nHOTEL LIMIT ALERT SYSTEM')
        print('1. View rooms\n2. Check in\n3. Check out\n4. Set room limit\n5. Exit')
        try:
            choice = input('Choice: ').strip()
            if choice == '5':
                print('Goodbye!')
                break
            if choice == '1':
                print('Room | Guests / Limit | Occupancy | Status')
                for number, room in rooms.items():
                    print(f"{number} | {room['guests']}/{room['limit']} | {100*room['guests']/room['limit']:.1f}% | {status(room)}")
                continue
            if choice not in ('2', '3', '4'):
                raise ValueError('Invalid menu choice.')
            number = input('Room number: ').strip()
            if number not in rooms:
                raise ValueError('Room not found.')
            count = int(input('New limit: ' if choice == '4' else 'Number of guests: '))
            # Update a copy so a failed save does not alter the in-memory record.
            updated = rooms[number].copy()
            action = {'2': check_in, '3': check_out, '4': set_limit}[choice]
            message = action(updated, count)
            new_rooms = dict(rooms)
            new_rooms[number] = updated
            save_rooms(new_rooms)
            rooms = new_rooms
            print('Success:', message)
        except (ValueError, LimitExceededError, OSError) as error:
            print('Error:', error)
        except (EOFError, KeyboardInterrupt):
            print('\nExiting.')
            break

if __name__ == '__main__':
    main()
