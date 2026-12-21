#!/usr/bin/env python3

import sys

number = len(sys.argv) - 1

if number == 0:
    print("none")
else:
    print(f"parameters: {number}")

    for parameter in sys.argv[1:]:
        print(f"{parameter}: {len(parameter)}")
