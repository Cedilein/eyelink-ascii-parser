
from enum import StrEnum

MISSING = '.'
RESOLUTION = 'RES'

class Prefix(StrEnum):
    HEADER = '**'
    MESSAGE = 'MSG'
    INPUT = 'INPUT'
    EVENTS = 'EVENTS'
    SAMPLES = 'SAMPLES'
    PRESCALER = 'PRESCALER'
    VELOCITY_PRESCALER = 'VPRESCALER'
    START = 'START'
    END = 'END'
    PUPIL = 'PUPIL'
    START_FIXATION = 'SFIX'
    END_FIXATION = 'EFIX'
    START_SACCADE = 'SSACC'
    END_SACCADE = 'ESACC'
    START_BLINK = 'SBLINK'
    END_BLINK = 'EBLINK'


class EventType(StrEnum):
    SAMPLE = ''
    FIXATION = Prefix.END_FIXATION
    SACCADE = Prefix.END_SACCADE
    BLINK = Prefix.END_BLINK
    START = Prefix.START
    END = Prefix.END
 
