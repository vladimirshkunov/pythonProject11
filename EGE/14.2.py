def count0(x):
    k = 0  # счетчик подходящих цифр
    while x > 0:
        if x % 7 == 0:
            k += 1  # увеличиваем счетчик
        x //= 7
    return k

def decimal_to_any(decimal, base):
    if decimal == 0:
        return '0'
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ''
    while decimal > 0:
        digit = decimal % base
        result = digits[digit] + result  # добавляем цифру в начало
        decimal //= base
    return result


for x in range(2300, 0, -1):  # по убыванию, поскольку ищем максимальное значение
    a = 7**350 + 7**150 - x
    if count0(a) == 200:
        print(x)
        break
