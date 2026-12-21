#!/usr/bin/env python3

import sys

number = len(sys.argv) - 1

if number == 1:
    count = 0

    for character in sys.argv[1]:
        if character == "z":
            print("z", end="")
            count += 1

    if count == 0:
        print("none")
    else:
        print()
else:
    print("none")
