from typing import Any
from grammar import PRODUCTION_BY_PREFIX, typedefault
from symbols import Prefix


supported_prefixes = [
    Prefix.SAMPLE,
    Prefix.END_FIXATION,
    Prefix.END_SACCADE,
    Prefix.END_BLINK,
]           


def parse(asc_file, prefixes:list[Prefix]=None) -> dict[str,list[Any]]:

    if not prefixes:
        prefixes = supported_prefixes

    invalid_prefixes = set(prefixes).difference(supported_prefixes)
    if len(invalid_prefixes) > 0:
        raise ValueError(f"invalid prefixes {invalid_prefixes}")


    data_labels = {
        label
        for prefix in prefixes
        for label in PRODUCTION_BY_PREFIX.get(prefix).labels
    }
    data_defaults = {
        label:typedefault(type_)
        for prefix in prefixes
        for label in PRODUCTION_BY_PREFIX.get(prefix).labels
        for type_ in PRODUCTION_BY_PREFIX.get(prefix).types
    }
    data = {label:[] for label in data_labels}


    with open(asc_file, mode='r') as file:

        for line in file:

            prefix = parse_prefix(line)
            if prefix not in prefixes:
                continue

            tokens = line.split()
            expression = parse_tokens(prefix, tokens)

            for label, values in data.items():
                value = expression.get(label, data_defaults.get(label))
                values.append(value)

    return data


def parse_prefix(line:str) -> Prefix | None:

    if not line or len(line.strip()) <= 0:
        return None
    
    prefix_token = line.split(None, 1)[0]

    if prefix_token.isnumeric():
        return Prefix.SAMPLE

    try:
        return Prefix(prefix_token)
    except ValueError:
        return None


def parse_tokens(prefix:Prefix, tokens:list[str]) -> dict[str,Any]:

    if not isinstance(prefix, Prefix):
        raise ValueError(f"invalid prefix '{prefix}'")

    production = PRODUCTION_BY_PREFIX.get(prefix)
    if production is None:
        raise NotImplementedError(f"no production rule specified for prefix '{prefix}'")

    expression = production.parse(tokens)
    return expression


if __name__ == '__main__':
    ...
