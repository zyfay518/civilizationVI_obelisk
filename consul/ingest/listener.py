#!/usr/bin/env python3
import argparse

def main():
    p = argparse.ArgumentParser(description='Obelisk listener (MVP placeholder)')
    p.add_argument('--log', default='Lua.log')
    args = p.parse_args()
    print(f'[obelisk] listener placeholder, log={args.log}')

if __name__ == '__main__':
    main()
