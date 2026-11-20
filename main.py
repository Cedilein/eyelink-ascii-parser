
from typing import NamedTuple
import csv

class Prefix(NamedTuple):
    HEADER = '**'
    MESSAGE = 'MSG'
    INPUT = 'INPUT'
    PRESCALER = 'PRESCALER'
    VELOCITY_PRESCALER = 'VPRESCALER'
    START = 'START'
    END = 'END'
    PUPIL = 'PUPIL'
    EVENTS = 'EVENTS'
    SAMPLES = 'SAMPLES'
    START_FIXATION = 'SFIX'
    END_FIXATION = 'EFIX'
    START_SACCADE = 'SSACC'
    END_SACCADE = 'ESACC'
    START_BLINK = 'SBLINK'
    END_BLINK = 'EBLINK'


def main() -> None:
    data = []
    messages = []

    with open('PJoS02.asc', mode='r') as file:
        for line in file:
            line = line.split()
            if len(line) == 0:
                continue
            token = line[0]
            if token == Prefix.MESSAGE:
                messages.append(line)
            if token in Prefix():
                continue
            else:
                data.append(line)

    with open('messages.csv', mode='w') as file:
        writer = csv.writer(file)
        writer.writerow(['time', 'message'])
        for line in messages:
            writer.writerow([line[1], ' '.join(line[2:])])
    
    # with open('test.csv', mode='w') as file:
    #     writer = csv.writer(file)
    #     writer.writerow(['time', 'gaze_x', 'gaze_y', 'pupil_size', 'misc'])
    #     writer.writerows(data)


if __name__ == '__main__':
    main()
