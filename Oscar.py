#!/usr/bin/env python3

import sys

from colorama import Fore, Style, init
from modules import banner
from modules import gnt


def _pause():
  try:
    input(Fore.LIGHTMAGENTA_EX + "\n\n Back To The Menu ( Press Enter ... ) ")
  except (EOFError, KeyboardInterrupt):
    pass


def show_linux_note():
  banner.Oscar_Banner()
  print(Fore.RED + "\n We are currently developing for Linux; at the moment, only Windows is supported.")


def show_help():
  banner.Oscar_Banner()
  print(Fore.LIGHTWHITE_EX + "\n Help > README.md in the project root")
  print(Fore.RED + "\n Developer > Arash Abraham")
  print(Fore.YELLOW + "\n GitHub > https://github.com/arash-abraham")
  print(Fore.LIGHTCYAN_EX + "\n Reverse-shell listener: python Payloads/listeners/listener.py 0.0.0.0 4444")
  print(Fore.LIGHTCYAN_EX + " (or the Ruby one:    ruby Payloads/listeners/listener.rb 0.0.0.0 4444)")


def main():
  init()  # make ANSI colors work in the classic Windows console
  while True:
    banner.Oscar_Banner()
    banner.listoption()
    try:
      option = input(Fore.LIGHTWHITE_EX + "\n Oscar > ").strip()
    except (KeyboardInterrupt, EOFError):
      option = "5"

    if option == "1":
      gnt.win_keylogger()
    elif option == "2":
      gnt.win_reverse_shell()
    elif option == "3":
      show_linux_note()
      _pause()
    elif option == "4":
      show_help()
      _pause()
    elif option == "5":
      print(Fore.RED + "\n\n Good By Bro ... " + Style.RESET_ALL)
      sys.exit(0)
    else:
      banner.Oscar_Banner()
      print(Fore.LIGHTCYAN_EX + " Please select one of the desired options" + Style.RESET_ALL)
      _pause()


if __name__ == "__main__":
  main()