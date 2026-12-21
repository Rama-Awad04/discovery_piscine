#!/usr/bin/env python3

import sys

number = len(sys.argv) - 1

if number == 0:
    print("none")
else:
    for parameter in sys.argv[1:]:
        if not parameter.endswith("ism"):
            print(parameter + "ism")
