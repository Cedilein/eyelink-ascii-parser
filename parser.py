from typing import Any, Literal
from warnings import warn
from dataclasses import asdict

from containers import Saccade, Fixation, Blink, Sample, get_container
from constants import Prefix, EventType, MISSING

import numpy as np


class EyelinkAsciiParser:


    def __init__(self, key_cols=[]):

        self.key_cols = key_cols
        self.keys = []
        self.data = {}
        self.cache = { event_type:{} for event_type in list(EventType) }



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



    def store(self, key):
        self.keys.append(key)
        self.data[key] = []
        for event_cache in self.cache.values():
            event_cache[key] = []



    def clear(self):
        for event_cache in self.cache.values():
            for key in self.keys:
                event_cache[key].clear()



    def get_cache(self, event_type):
        if not event_type in self.cache.keys():
            raise ValueError(f"invalid event type '{event_type}'")
        return self.cache[event_type]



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
    def get_sample(cls, event_type, row):

        match event_type:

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



    def get_samples(self, event_type) -> dict[str, list[Any]]:

        samples = self.get_cache(event_type)

        for key in self.keys:

            if len(samples[key]) > 0:
                continue

            for row in self.data[key]:

                if len(row) == 0:
                    continue

                prefix = row[0]
                if event_type == EventType.SAMPLE and not prefix.isnumeric():
                    continue
                if event_type != EventType.SAMPLE and prefix != event_type:
                    continue

                samples[key].append(self.get_sample(event_type, row))

        return samples

        

    def create_view(self, event_type, samples) -> dict[str, list[Any]]:

        container = get_container(event_type)
        value_cols = container.get_fields()
        data = { col:[] for col in self.key_cols + value_cols }

        for key in self.keys:
            
            n_samples = len(samples[key])
            if n_samples <= 0:
                continue

            for col, value in zip(self.key_cols, key):
                data[col] = n_samples * [value]

            for event in samples[key]:
                for col, value in asdict(event).items():
                    data[col].append(value)

        return data



    def parse(self, event_type) -> dict[str, list[Any]]:
        samples = self.get_samples(event_type)
        view = self.create_view(event_type, samples)
        return view




