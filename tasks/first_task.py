def long_division(dividend, divider):
    if divider == 0:
        return "division by zero!!!"

    s1 = str(dividend)
    n = len(s1)
    result_str = [f"{dividend}|{divider}"]

    if dividend < divider:
        result_str.append(f"{dividend}|0")
        # result_str.append(" "* (n - len(str(dividend))) + str(dividend))
        return "\n".join(result_str)
    current = 0
    quotient = ""
    pos = 0
    steps_for_indent = []
    while pos < n:
        current = current * 10 + int(s1[pos])
        pos+=1
        if current < divider:
            if quotient != "":
                quotient+="0"
        else:
            temp = current // divider
            prod = temp * divider
            quotient += str(temp)
            in_head = current - prod
            indent = pos - len(str(current))
            steps_for_indent.append((indent, current, prod))
            current = in_head
    # начало вывода

    if not quotient:
        quotient = '0'

    f_indent, f_current, f_prod = steps_for_indent[0]
    fline = str(f_prod) + " " * (n - len(str(f_prod))) + "|" + quotient
    result_str.append(fline)

    for other_indent, other_current, other_prod in steps_for_indent[1:]:
        result_str.append(" " * other_indent + str(other_current))
        result_str.append(" " * other_indent + str(other_prod))

    indent = n - len(str(current))
    result_str.append(" " * indent + str(current))

    return "\n".join(result_str)
def main():
    print(long_division(123, 123))
    print()
    print(long_division(1, 1))
    print()
    print(long_division(15, 3))
    print()
    print(long_division(3, 15))
    print()
    print(long_division(12345, 25))
    print()
    print(long_division(1234, 1423))
    print()
    print(long_division(87654532, 1))
    print()
    print(long_division(24600, 123))
    print()
    print(long_division(4567, 1234567))
    print()
    print(long_division(246001, 123))
    print()
    print(long_division(123456789, 531))
    print()
    print(long_division(425934261694251, 12345678))


if __name__ == '__main__':
    main()
