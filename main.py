
from parser import EyelinkAsciiParser
from constants import EventType


def main() -> None:

    parser = EyelinkAsciiParser(['participant', 'session'])
    parser.read('PJoS02.asc', ('P01', 2))
    for key, value in parser.parse([EventType.SAMPLE, EventType.BLINK]).items():
        print(key, len(value))

    # with open('messages.csv', mode='w') as file:
    #     writer = csv.writer(file)
    #     writer.writerow(['time', 'message'])
    #     for line in messages:
    #         writer.writerow([line[1], ' '.join(line[2:])])
    
    # with open('test.csv', mode='w') as file:
    #     writer = csv.writer(file)
    #     writer.writerow(['time', 'gaze_x', 'gaze_y', 'pupil_size', 'misc'])
    #     writer.writerows(data)


if __name__ == '__main__':
    main()
