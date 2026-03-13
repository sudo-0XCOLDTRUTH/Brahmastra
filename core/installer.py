import subprocess
import shutil
import os

from config.tools import TOOLS, APT_TOOLS
from core.utils import run


def ensure_go_path():
    """
    Ensure Go binaries are accessible
    """

    go_bin = os.path.expanduser("~/go/bin")

    if go_bin not in os.environ["PATH"]:
        os.environ["PATH"] += ":" + go_bin
        print("[✓] Added Go tools to PATH\n")


def fix_httpx():
    """
    Fix conflict with Python httpx package
    """

    path = shutil.which("httpx")

    if path and "/usr/bin/httpx" in path:

        print("[!] Python httpx detected, replacing with ProjectDiscovery httpx\n")

        subprocess.run("pip uninstall httpx -y", shell=True)

        subprocess.run(
            "go install github.com/projectdiscovery/httpx/cmd/httpx@latest",
            shell=True
        )

        print("[✓] ProjectDiscovery httpx installed\n")


def fix_dirsearch():
    """
    Fix dirsearch pkg_resources error
    """

    try:

        subprocess.run(
            ["dirsearch", "-h"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

    except:

        print("[!] Fixing dirsearch dependencies\n")

        subprocess.run("pip install setuptools", shell=True)

        print("[✓] Dirsearch dependency fixed\n")


def tool_exists(tool):

    return shutil.which(tool) is not None


def install_tools():

    print("\n[ BRAHMASTRA ] Checking Environment\n")

    ensure_go_path()

    fix_httpx()

    fix_dirsearch()

    print("\n[ BRAHMASTRA ] Checking Required Tools\n")

    for tool, cmd in TOOLS.items():

        if not tool_exists(tool):

            ans = input(f"{tool} not installed. Install? (y/n): ")

            if ans.lower() == "y":

                run(cmd)

    for tool, cmd in APT_TOOLS.items():

        if not tool_exists(tool):

            ans = input(f"{tool} not installed. Install? (y/n): ")

            if ans.lower() == "y":

                run(cmd)

    print("\n[✓] Environment Ready\n")
