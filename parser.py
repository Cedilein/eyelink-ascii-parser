from typing import Any, Literal
from types import SimpleNamespace
from warnings import warn
from dataclasses import asdict

from containers import Saccade, Fixation, Blink, Sample, get_fields, Event, get_defaults, Start, End
from constants import Prefix, EventType, MISSING, RESOLUTION

import numpy as np


class EyelinkAsciiParser:


    def __init__(self, key_cols=[]):

        self.key_cols = key_cols
        self.keys = []
        self.data = {}
        self.cache = { event_type:{} for event_type in list(EventType) }
        self.recording_bounds = {}


    def store(self, key):
        self.keys.append(key)
        self.data[key] = []


    def clear(self):
        self.keys = []
        self.data = {}



    @classmethod
    def get_recording_bounds(cls, data, key):

        start = Start()
        end = End()
        
        for row in data[key]:
            event_type = cls.get_event_type(row)
            if event_type == EventType.START:
                start = cls.get_event(EventType.START, row)
                break

        for row in data[key][::-1]:
            event_type = cls.get_event_type(row)
            if event_type == EventType.END:
                end = cls.get_event(EventType.END, row)
                break

        return {
            'start': start.time,
            'end': end.time,
        }



    def read(self, path, key=()):

        if len(key) != len(self.key_cols):
            raise ValueError(f'mismatch in key values, expected {len(self.key_cols)} actual {len(key)}')

        if key in self.keys:
            warn(f'parser already contains key with value {key}, not caching file')
            return
        self.store(key)

        with open(path, mode='r') as file:
            for line in file:
                line = line.split()
                self.data[key].append(line)

        self.recording_bounds[key] = self.get_recording_bounds(self.data, key)
    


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
 


    @staticmethod
    def get_event_type(row):

        if len(row) == 0:
            return None
        
        prefix = row[0]

        if prefix.isnumeric():
            return EventType.SAMPLE
            
        try:
            event_type = EventType(prefix)
        except ValueError:
            return None

        return event_type



    @classmethod
    def get_event(cls, event_type, row):

        match event_type:

            case EventType.START:
                return Start(
                    time=cls.astype(row[1], int),
                    eye=row[2],
                    data_types=row[3:],
                )

            case EventType.END:
                return End(
                    time=cls.astype(row[1], int),
                    data_types=row[3:row.index(RESOLUTION)],
                    resolution=row[row.index(RESOLUTION)+1:],
                )

            case EventType.SAMPLE:
                return Sample(
                    time=cls.astype(row[0], int),
                    x=cls.astype(row[1], float),
                    y=cls.astype(row[2], float),
                    pupil=cls.astype(row[3], float),
                )

            case EventType.FIXATION:
                return Fixation(
                    eye=row[1],
                    time_start=cls.astype(row[2], int),
                    time_end=cls.astype(row[3], int),
                    duration=cls.astype(row[4], int), 
                    x=cls.astype(row[5], float),
                    y=cls.astype(row[6], float),
                    pupil=cls.astype(row[7], int),
                )

            case EventType.SACCADE:
                return Saccade(
                    eye=row[1],
                    time_start=cls.astype(row[2], int),
                    time_end=cls.astype(row[3], int),
                    duration=cls.astype(row[4], int),
                    x_start=cls.astype(row[5], float),
                    y_start=cls.astype(row[6], float),
                    x_end=cls.astype(row[7], float),
                    y_end=cls.astype(row[8], float),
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
                raise ValueError(f"invalid event type '{event_type}'")



    def parse(self, event_types) -> list[Event]:

        defaults = get_defaults(event_types)
        sample_cols = list(defaults.keys())
        samples = { col:[] for col in self.key_cols + sample_cols }

        for key in self.keys:
            for row in self.data[key]:

                event_type = self.get_event_type(row)
                if event_type is None:
                    continue

                event = self.get_event(event_type, row)

                for col in defaults.keys():
                    value = getattr(event, col, defaults[col])
                    samples[col].append(value)

                for col, value in zip(self.key_cols, key):
                    samples[col].append(value)

        return samples

        


