#!/usr/bin/env python3

import sys
import re

number = len(sys.argv) - 1

if number == 2:
    result = re.findall(re.escape(sys.argv[1]), sys.argv[2])

    if len(result) > 0:
        print(len(result))
    else:
        print("none")
else:
    print("none")
