"""Rules for the 'base' seed."""
from datoso_seed_base.dats import BaseDat

# Template: replace with header fields your DATs really have (see docs/seeds/writing-a-seed.md).
rules = [
    {
        'name': 'Base Dat',
        '_class': BaseDat,
        'seed': 'Base',
        'priority': 0,
        'rules': [
            {
                'key': 'url',
                'operator': 'contains',
                'value': 'www._base.org',
            },
            {
                'key': 'homepage',
                'operator': 'eq',
                'value': '_base',
            },
        ],
    },
]


def get_rules() -> list:
    """Get the rules."""
    return rules
