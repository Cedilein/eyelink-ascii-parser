from typing import Any, Literal
from warnings import warn
from dataclasses import fields, asdict

from containers import Saccade, Fixation, Blink
from constants import Prefix, EventType, MISSING

import numpy as np


class EyelinkAsciiParser:


    def __init__(self, key_cols=[]):

        self.key_cols = key_cols
        self.keys = []
        self.data = {}
        self.fixations = {}
        self.saccades = {}
        self.blinks = {}



    def read(self, path, key=()):

        if len(key) != len(self.key_cols):
            raise ValueError(f'mismatch in key values, expected {len(self.key_cols)} actual {len(key)}')

        if key in self.keys:
            warn(f'parser already contains key with value {key}, not caching file')
            return
        self.cache(key)

        with open(path, mode='r') as file:
            for line in file:
                line = line.split()
                self.data[key].append(line)



    def cache(self, key):
        self.keys.append(key)
        self.data[key] = []
        self.fixations[key] = []
        self.saccades[key] = []
        self.blinks[key] = []



    def clear_cache(self):
        for key in self.keys:
            self.data[key].clear()
            self.fixations[key].clear()
            self.saccades[key].clear()
            self.blinks[key].clear()
                     


    def get_event_cache(self, event_type):
        match event_type:
            case EventType.FIXATION:
                return self.fixations
            case EventType.SACCADE:
                return self.saccades
            case EventType.BLINK:
                return self.blinks
            case _:
                raise ValueError(f'invalid event type {event_type}')



    @staticmethod
    def astype(value, type_:Literal[int, float]):
        if type_ in [int, float]:
            if value == MISSING:
                return np.nan
            try:
                return type_(value)
            except:
                raise ValueError(f'could not convert {type(value)} to {type_}: {value}')
        return value
 


    @classmethod
    def get_event(cls, event_type, row):
        match event_type:
            case EventType.FIXATION:
                return Fixation(
                    eye=row[1],
                    time_start=cls.astype(row[2], int),
                    time_end=cls.astype(row[3], int),
                    duration=cls.astype(row[4], int), 
                    pos_x=cls.astype(row[5], float),
                    pos_y=cls.astype(row[6], float),
                    pupil=cls.astype(row[7], int),
                )
            case EventType.SACCADE:
                return Saccade(
                    eye=row[1],
                    time_start=cls.astype(row[2], int),
                    time_end=cls.astype(row[3], int),
                    duration=cls.astype(row[4], int),
                    pos_x_start=cls.astype(row[5], float),
                    pos_y_start=cls.astype(row[6], float),
                    pos_x_end=cls.astype(row[7], float),
                    pos_y_end=cls.astype(row[8], float),
                    amplitude=cls.astype(row[9], float),
                    velocity=cls.astype(row[10], float),
                )
            case EventType.BLINK:
                return Blink(
                    eye=row[1],
                    time_start=cls.astype(row[2], int),
                    time_end=cls.astype(row[3], int),
                    duration=cls.astype(row[4], int), 
                )
            case _:
                return None



    def get_events(self, event_type) -> dict[str, list[Any]]:

        events = self.get_event_cache(event_type)

        for key in self.keys:

            if len(events[key]) > 0:
                continue

            for row in self.data[key]:

                if len(row) == 0:
                    continue

                prefix = row[0]
                if prefix != event_type:
                    continue

                events[key].append(self.get_event(event_type, row))
        

        for key in self.keys:
            
            n_events = len(events[key])
            if n_events <= 0:
                continue

            event_container = type(events[key][0])
            event_cols = [field.name for field in fields(event_container)]
            out = {col:[] for col in self.key_cols + event_cols}

            for col, value in zip(self.key_cols, key):
                out[col] = n_events * [value]

            for event in events[key]:
                for col, value in asdict(event).items():
                    out[col].append(value)

        return out


   
   

                









    

                






