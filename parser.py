from typing import Any
from grammar import PRODUCTION_BY_PREFIX, typedefault, Ignore
from symbols import Prefix


def parse(asc_file, prefixes:list[Prefix]=None) -> dict[str,list[Any]]:

    if not prefixes:
        prefixes = list(Prefix)

    data_labels = set()
    data_defaults = {}

    for prefix in prefixes:

        production = PRODUCTION_BY_PREFIX.get(prefix)
        if not production:
            raise ValueError(f"invalid prefix: {prefix}")

        data_defaults[prefix] = []

        for field in production.fields:
            
            type_ = production.types[field]
            if type_ is Ignore:
                continue
            data_defaults[prefix].append(typedefault(type_))

            label = production.labels[field]
            data_labels.add(label)

    data = {label:[] for label in data_labels}

    with open(asc_file, mode='r') as file:

        for line in file:

            line = line.strip()

            prefix = parse_prefix(line)
            if prefix not in prefixes:
                continue
            
            production = PRODUCTION_BY_PREFIX.get(prefix)
            total_fields = production.fields.stop - 1
            tokens = line.split(None, total_fields)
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
    print(parse('data/PJoS02.asc', [Prefix.START]))
