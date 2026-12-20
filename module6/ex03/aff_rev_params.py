#!/usr/bin/env python3

import sys

number = len(sys.argv) - 1

if number >= 2:
    for param in reversed(sys.argv[1:]):
        print(param)
else:
    print("none")
