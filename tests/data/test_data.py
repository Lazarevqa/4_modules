VALID_CARD = {
    'number': '4444 4444 4444 4441',   # обязательно с пробелами
    'month': '12',
    'year': '25',
    'owner': 'Ivan Petrov',
    'cvv': '123'
}

DECLINED_CARD = {
    'number': '4444 4444 4444 4442',
    'month': '12',
    'year': '25',
    'owner': 'Ivan Petrov',
    'cvv': '123'
}

INVALID_CARDS = [
    {'number': '4444 4444 4444 444', 'month': '12', 'year': '25', 'owner': 'Test', 'cvv': '123'},
    {'number': 'abcd 1234 5678 9012', 'month': '12', 'year': '25', 'owner': 'Test', 'cvv': '123'},
    {'number': '4444 4444 4444 4441', 'month': '13', 'year': '25', 'owner': 'Test', 'cvv': '123'},
    {'number': '4444 4444 4444 4441', 'month': '12', 'year': '24', 'owner': 'Test', 'cvv': '123'},
    {'number': '4444 4444 4444 4441', 'month': '12', 'year': '25', 'owner': '', 'cvv': '123'},
    {'number': '4444 4444 4444 4441', 'month': '12', 'year': '25', 'owner': 'Test', 'cvv': '12'},
]