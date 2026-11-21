
from dataclasses import dataclass


@dataclass
class Saccade:
    eye: str
    time_start: int
    time_end: int
    duration: int
    pos_x_start: float
    pos_y_start: float
    pos_x_end: float
    pos_y_end: float
    amplitude: float
    velocity: float


@dataclass
class Fixation:
    eye: str
    time_start: int
    time_end: int
    duration: int 
    pos_x: float
    pos_y: float
    pupil: float


@dataclass
class Blink:
    eye: str
    time_start: int
    time_end: int
    duration: int  
    
