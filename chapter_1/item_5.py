from urllib.parse import parse_qs

my_values = parse_qs(
    'red=5&blue=0&green=',
    keep_blank_values=True
)
print(my_values)
print()

#red = int(my_values.get('red', [''])[0] or 0)
#green = int(my_values.get('green', [''])[0] or 0)
#opacity = int(my_values.get('opacity', [''])[0] or 0  )

green_str = my_values.get('green', [''])

if green_str[0]:
    green = int(green_str[0])
else:
    green = 0

def get_first_int(values, key, default=0):
    found = values.get(key, [''])

    if found[0]:
        return int(found[0])

    return default


red = get_first_int(my_values, 'red')
blue = get_first_int(my_values, 'blue')
green = get_first_int(my_values, 'green')
opacity = get_first_int(my_values, 'opacity')