names: list[str] = ['lisa', 'barbara', 'jia', 'nika', 'sady', 'annie','xangling',
                    'innfa', 'kexing', 'mona']

long_names: list[str] = [name for name in names if len(name) > 4]
print(f'The names comtain more then 4 latter is : {long_names}')