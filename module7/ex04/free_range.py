#!/usr/bin/env python3

import sys

number = len(sys.argv) - 1

if number == 2:
    first = int(sys.argv[1])
    second = int(sys.argv[2])

    if first < second:
        result = list(range(first, second + 1))
        print(result)
    else:
        print("none")
else:
    print("none")
