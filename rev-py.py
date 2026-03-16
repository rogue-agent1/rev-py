#!/usr/bin/env python3
"""Reverse lines or characters."""
import sys,argparse
def main():
    p=argparse.ArgumentParser();p.add_argument("file",nargs="?");p.add_argument("-l","--lines",action="store_true")
    a=p.parse_args();lines=(open(a.file) if a.file else sys.stdin).readlines()
    if a.lines:
        for line in reversed(lines): print(line,end="")
    else:
        for line in lines: print(line.rstrip("\n")[::-1])
if __name__=="__main__": main()
