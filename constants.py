
from typing import NamedTuple

MISSING = '.'

class Prefix(NamedTuple):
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


class EventType(NamedTuple):
    FIXATION = Prefix.END_FIXATION
    SACCADE = Prefix.END_SACCADE
    BLINK = Prefix.END_BLINK
 
