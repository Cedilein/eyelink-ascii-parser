from typing import Any
from grammar import PRODUCTIONS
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

    data_columns = {
            name
            for prefix in prefixes
            for name in PRODUCTIONS[prefix].names
            }
    data = {column:[] for column in data_columns}


    with open(asc_file, mode='r') as file:
        lines = file.readlines()
    
    file_prefixes = [parse_prefix(line) for line in lines]
    line_indices = [
        index 
        for index, prefix in enumerate(file_prefixes)
        if prefix in prefixes
    ]


    for index in line_indices:

        line = lines[index]
        prefix = file_prefixes[index]
        tokens = line.split()
        expression = parse_tokens(prefix, tokens)

        for name, value in expression.items():
            data[name].append(value)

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

    production = PRODUCTIONS.get(prefix)
    if production is None:
        raise NotImplementedError(f"no production rule specified for prefix '{prefix}'")

    expression = production.parse(tokens)
    return expression


if __name__ == '__main__':
    print(parse('PJoS02.asc'))

