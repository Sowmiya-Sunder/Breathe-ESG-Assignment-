def normalize_unit(unit):

    unit_mapping = {
        'kwh': 'kWh',
        'ltr': 'Liters',
        'liters': 'Liters',
        'l': 'Liters',
    }

    return unit_mapping.get(unit, unit)