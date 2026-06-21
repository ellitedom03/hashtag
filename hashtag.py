#!/usr/bin/env python3
"""HashTag — Extract and analyze hashtags. HamdenTwins Digital. MIT."""
import sys, re, argparse
from collections import Counter
V="1.0.0"
def main():
    p = argparse.ArgumentParser(description=f"HashTag v{V}")
    p.add_argument("file",nargs="?",default="-")
    p.add_argument("--top","-n",type=int,default=10)
    a = p.parse_args()
    text = sys.stdin.read() if a.file=="-" else open(a.file).read()
    tags = re.findall(r'#([a-zA-Z0-9_]+)', text)
    for tag, count in Counter(tags).most_common(a.top):
        print(f"  #{tag}: {count}")
    print(f"\n  Total unique tags: {len(set(tags))}")

if __name__=="__main__": main()
