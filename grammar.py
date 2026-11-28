from typing import Any, Literal
from symbols import Prefix, MISSING


def typedefault(type_:type):
    if issubclass(type_, (int, float)):
        return float('nan')
    return None


def astype(value, type_:type):
    if type_ in [int, float]:
        if value == MISSING:
            return float('nan')
        try:
            return type_(value)
        except:
            raise ValueError(f'could not convert {type(value)} to {type_}: {value}')
    return value


class Production:

    def __init__(self, fields:list[tuple[str,int,type]]):

        self.fields = range(len(fields))
        self.labels:list[str] = []
        self.positions:list[int] = []
        self.types:list[type] = []

        for field in fields:
            self.labels.append(field[0])
            self.positions.append(field[1])
            self.types.append(field[2])
 

    def parse(self, tokens:list[str]) -> dict[str,Any]:

        expression = {}

        for field in self.fields:
            name = self.labels[field]
            position = self.positions[field]
            type_ = self.types[field]

            token = tokens[position]
            data = astype(token, type_)
            expression.update({name: data})

        return expression


PRODUCTIONS = {

    Prefix.SAMPLE: Production([
        ('time' , 0, int),
        ('x'    , 1, float),
        ('y'    , 2, float),
        ('pupil', 3, float),
    ]),

    Prefix.END_FIXATION: Production([
        ('eye'       , 1, str),
        ('time_start', 2, int),
        ('time_end'  , 3, int),
        ('duration'  , 4, int), 
        ('x'         , 5, float),
        ('y'         , 6, float),
        ('pupil'     , 7, int),
    ]),

    Prefix.END_SACCADE: Production([
        ('eye'       ,  1, str),
        ('time_start',  2, int),
        ('time_end'  ,  3, int),
        ('duration'  ,  4, int),
        ('x_start'   ,  5, float),
        ('y_start'   ,  6, float),
        ('x_end'     ,  7, float),
        ('y_end'     ,  8, float),
        ('amplitude' ,  9, float),
        ('velocity'  , 10, float),
    ]),

    Prefix.END_BLINK: Production([
        ('eye'       , 1, str),
        ('time_start', 2, int),
        ('time_end'  , 3, int),
        ('duration'  , 4, int), 
    ]),
}
 
