#!/usr/bin/env python3
import os
t = os.path.join(os.path.dirname(__file__), "templates")
for a in sorted(os.listdir(t)):
    p=os.path.join(t,a)
    if os.path.isdir(p):
        langs=[f[:-4] for f in os.listdir(p) if f.endswith(".txt")]
        print(a, "->", ", ".join(langs))
