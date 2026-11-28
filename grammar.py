from typing import Any
from symbols import Prefix, MISSING
import yaml


class GrammarException(Exception):
    """Thrown in case of invalid grammar.yml file."""
    pass


class Ignore:
    pass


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
            raise ValueError(f"could not convert {type(value)} to {type_}: {value}")
    return value


def totype(string:str) -> type:
    match string:
        case 'str'   : return str
        case 'int'   : return int
        case 'float' : return float
        case 'bool'  : return bool
        case 'ignore': return Ignore
        case _: raise GrammarException(f"unsupported type: {string}")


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

            if position >= len(tokens):
                break

            token = tokens[position]
            data = astype(token, type_)
            expression.update({name: data})

        return expression


PRODUCTION_BY_PREFIX:dict[Prefix,Production] = {}
with open('grammar.yml', mode='r') as file:
    
    grammar = yaml.safe_load(file)

    for prefix, fields in grammar.items():

        fields_ = []

        for i, field in enumerate(fields):
            
            type_ = totype(field['type'])
            if type_ is Ignore:
                continue

            fields_.append([field['label'], i, type_])

        try:
            prefix = Prefix(prefix)
        except ValueError:
            raise GrammarException(f"invalid prefix: {prefix}")

        PRODUCTION_BY_PREFIX[prefix] = Production(fields_)

