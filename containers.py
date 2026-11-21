
from dataclasses import dataclass, fields
from constants import EventType

import numpy as np



def get_default(event_type):
    match event_type:
        case EventType.SAMPLE:
            return Sample()
        case EventType.FIXATION:
            return Fixation()
        case EventType.SACCADE:
            return Saccade()
        case EventType.BLINK:
            return Blink()
        case _:
            raise ValueError(f"invalid event type '{event_type}'")



def get_fields(event_types):
    return list({
        field
        for event_type in event_types
        for field in get_default(event_type).get_fields()
    })



def get_defaults(event_types):

    defaults = {}

    for event_type in event_types:
        event = get_default(event_type)
        for field in event.get_fields():
            defaults[field] = getattr(event, field)

    return defaults



@dataclass
class Event:
    @classmethod
    def get_fields(cls):
        return [field.name for field in fields(cls)]



@dataclass
class Saccade(Event):
    eye: str = None
    time_start: int = np.nan
    time_end: int = np.nan
    duration: int = np.nan
    x_start: float = np.nan
    y_start: float = np.nan
    x_end: float = np.nan
    y_end: float = np.nan
    amplitude: float = np.nan
    velocity: float = np.nan

    @property
    def time(self):
        return self.time_start



@dataclass
class Fixation(Event):
    eye: str = None
    time_start: int = np.nan
    time_end: int = np.nan
    duration: int  = np.nan
    x: float = np.nan
    y: float = np.nan
    pupil: float = np.nan

    @property
    def time(self):
        return self.time_start



@dataclass
class Blink(Event):
    eye: str = None
    time_start: int = np.nan
    time_end: int = np.nan
    duration: int = np.nan

    @property
    def time(self):
        return self.time_start



@dataclass
class Sample(Event):
    time: int = np.nan
    x: float = np.nan
    y: float = np.nan
    pupil: float = np.nan



@dataclass
class Start(Event):
    time: int = np.nan
    eye: str = None
    data_types: list[str] = None



@dataclass
class End(Event):
    time: int = np.nan
    data_types: list[str] = None
    resolution: tuple[float, float] = None
