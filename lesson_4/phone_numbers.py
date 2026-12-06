import re

phone_numbers =('0964567654', '38 0976787654', '+380506780098', '096-456-76-54', '096 456 76 54', '(+38)0506780098', '44555', '196 4567654', '9964567654', '0864567654', '480976787654', '361976787654', '09645676544', '380976787654456', '+0964567654', '(+38)020-373-12-21', '(+37)0506780098')

matches = re.compile(r'(?:\(?\+?38\)?)?[ -]?0[569]\d[ -]?\d{3}[ -]?\d{2}[ -]?\d{2}')

for number in phone_numbers:
    if matches.fullmatch(number):
        print(f"Number: {number} is correct!")
    else:
        print(f"Number: {number} is not correct!")