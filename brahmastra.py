import argparse
import os

from core.installer import install_tools
from core.runner import run_pipeline

BANNER = r"""

██████╗ ██████╗  █████╗ ██╗  ██╗███╗   ███╗ █████╗ ███████╗████████╗██████╗  █████╗
██╔══██╗██╔══██╗██╔══██╗██║  ██║████╗ ████║██╔══██╗██╔════╝╚══██╔══╝██╔══██╗██╔══██╗
██████╔╝██████╔╝███████║███████║██╔████╔██║███████║███████╗   ██║   ██████╔╝███████║
██╔══██╗██╔══██╗██╔══██║██╔══██║██║╚██╔╝██║██╔══██║╚════██║   ██║   ██╔══██╗██╔══██║
██████╔╝██║  ██║██║  ██║██║  ██║██║ ╚═╝ ██║██║  ██║███████║   ██║   ██║  ██║██║  ██║
╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝  ╚═╝╚══════╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝

BRAHMASTRA Framework
Made by 0XCOLDTRUTH
"""

def main():

    parser = argparse.ArgumentParser()

    parser.add_argument("-d","--domains",required=True)

    args = parser.parse_args()

    os.makedirs("output",exist_ok=True)

    print(BANNER)

    install_tools()

    run_pipeline(args.domains)

    print("\nScan completed.\n")

if __name__ == "__main__":
    main()
