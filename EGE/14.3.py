from string import ascii_letters

letters_29 = ('0123456789' + ascii_letters)[:29]
for x in letters_29:
    a = int('923' + x + '874', 29) + int('524' + x + '6152', 29)
    # a = int(f'923{x}874', 29) + int('524{x}6152', 29)
    if a % 28 == 0:
        print(x, a // 28)
