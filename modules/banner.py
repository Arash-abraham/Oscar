#!/usr/bin/env python3

import os
import platform

from colorama import Fore, Style


def Oscar_Banner():
    os.system("cls" if platform.system() == "Windows" else "clear")
    print(Fore.RED + """

 ▒█████       ██████     ▄████▄      ▄▄▄          ██▀███   
▒██▒  ██▒   ▒██    ▒    ▒██▀ ▀█     ▒████▄       ▓██ ▒ ██▒
▒██░  ██▒   ░ ▓██▄      ▒▓█    ▄    ▒██  ▀█▄     ▓██ ░▄█ ▒
▒██   ██░     ▒   ██▒   ▒▓▓▄ ▄██▒   ░██▄▄▄▄██    ▒██▀▀█▄        
░ ████▓▒░   ▒██████▒▒   ▒ ▓███▀ ░    ▓█   ▓██▒   ░██▓ ▒██▒
░ ▒░▒░▒░    ▒ ▒▓▒ ▒ ░   ░ ░▒ ▒  ░    ▒▒   ▓▒█░   ░▒▓ ░▒▓░      By Arash-Abraham ...
  ░ ▒ ▒░    ░ ░▒  ░ ░     ░  ▒        ▒   ▒▒ ░     ░▒ ░ ▒░
░ ░ ░ ▒     ░  ░  ░     ░             ░   ▒        ░░   ░ 
    ░ ░           ░     ░ ░               ░  ░      ░     
                        ░                                 

            """ + Style.RESET_ALL)


def listoption():
    print(Fore.RED + " [" + Fore.WHITE + "-" + Fore.RED + "]" + Fore.WHITE + " Choose one of the options \n")
    print(Fore.RED + " [1]" + Fore.WHITE + " Windows keylogger        " + Fore.RED + "[2]" + Fore.WHITE + " Windows reverse shell\n")
    print(Fore.RED + " [3]" + Fore.WHITE + " Linux keylogger (soon)   " + Fore.RED + "[4]" + Fore.WHITE + " Help & Developer\n")
    print(Fore.RED + " [5]" + Fore.WHITE + " Exit . . .\n")