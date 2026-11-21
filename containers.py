
from dataclasses import dataclass, fields
from constants import EventType



def get_container(event_type):
    match event_type:
        case EventType.SAMPLE:
            return Sample
        case EventType.FIXATION:
            return Fixation 
        case EventType.SACCADE:
            return Saccade 
        case EventType.BLINK:
            return Blink 
        case _:
            raise ValueError(f"invalid event type '{event_type}'")



@dataclass
class Event:
    @classmethod
    def get_fields(cls):
        return [field.name for field in fields(cls)]



@dataclass
class Saccade(Event):
    eye: str
    time_start: int
    time_end: int
    duration: int
    x_start: float
    y_start: float
    x_end: float
    y_end: float
    amplitude: float
    velocity: float



@dataclass
class Fixation(Event):
    eye: str
    time_start: int
    time_end: int
    duration: int 
    x: float
    y: float
    pupil: float



@dataclass
class Blink(Event):
    eye: str
    time_start: int
    time_end: int
    duration: int



@dataclass
class Sample(Event):
    time: int
    x: float
    y: float
    pupil: float

    
