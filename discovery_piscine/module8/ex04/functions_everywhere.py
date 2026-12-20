#!/usr/bin/env python3
import sys


def shrink(text: str):
    print(text[:8])


def enlarge(text: str):
    while len(text) < 8:
        text += "Z"
    print(text)


args = sys.argv[1:]
if not args:
    print("none")

else:
    for arg in args:
        if len(arg) > 8:
            shrink(arg)
        elif len(arg) < 8:
            enlarge(arg)
        else:
            print(arg)