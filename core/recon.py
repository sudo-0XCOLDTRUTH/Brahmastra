import os
import shutil
from core.utils import run
OUTPUT = "output"


def recon(domain_file):

    print("\n[ BRAHMASTRA v1 ] Recon Phase\n")

    os.makedirs(OUTPUT, exist_ok=True)

    # -----------------------------
    # 1️⃣ Subdomain Discovery
    # -----------------------------
    if os.path.exists(domain_file):

        run(f"subfinder -dL {domain_file} -o {OUTPUT}/subdomains.txt")

    else:
        print("[-] domains.txt missing")
        return


    # -----------------------------
    # 2️⃣ Alive Domains (HTTPX FIX)
    # -----------------------------
    if os.path.exists(f"{OUTPUT}/subdomains.txt"):

        httpx_bin = None

        if shutil.which("httpx-toolkit"):
            httpx_bin = "httpx-toolkit"

        elif shutil.which("httpx"):
            httpx_bin = "httpx"

        elif os.path.exists(os.path.expanduser("~/go/bin/httpx")):
            httpx_bin = os.path.expanduser("~/go/bin/httpx")

        if httpx_bin:

            run(
                f"{httpx_bin} -silent -l {OUTPUT}/subdomains.txt "
                f"-p 80,443,8080,8000,8888 "
                f"-o {OUTPUT}/alive.txt"
            )

        else:
            print("[-] httpx not found")

    else:
        print("[-] subdomains.txt missing — skipping httpx")


    # -----------------------------
    # 3️⃣ GAU
    # -----------------------------
    if os.path.exists(f"{OUTPUT}/alive.txt"):

        run(f"gau < {OUTPUT}/alive.txt > {OUTPUT}/gau.txt")

    else:
        print("[-] alive.txt missing — skipping gau")


    # -----------------------------
    # 4️⃣ Waybackurls
    # -----------------------------
    if os.path.exists(f"{OUTPUT}/alive.txt"):

        run(f"waybackurls < {OUTPUT}/alive.txt > {OUTPUT}/wayback.txt")

    else:
        print("[-] alive.txt missing — skipping waybackurls")


    # -----------------------------
    # 5️⃣ Combine URLs
    # -----------------------------
    run(
        f"cat {OUTPUT}/gau.txt {OUTPUT}/wayback.txt 2>/dev/null "
        f"| sort -u > {OUTPUT}/urls.txt"
    )


    # -----------------------------
    # 6️⃣ Katana Crawling (FIXED)
    # -----------------------------
    if os.path.exists(f"{OUTPUT}/alive.txt"):

        katana_bin = None

        if shutil.which("katana"):
            katana_bin = "katana"

        elif os.path.exists(os.path.expanduser("~/go/bin/katana")):
            katana_bin = os.path.expanduser("~/go/bin/katana")

        if katana_bin:

            run(
                f"{katana_bin} -list {OUTPUT}/alive.txt "
                f"-depth 3 "
                f"-jc "
                f"-silent "
                f"-o {OUTPUT}/katana.txt"
            )

        else:
            print("[-] katana not installed")

    else:
        print("[-] alive.txt missing — skipping katana")


    # -----------------------------
    # 7️⃣ Merge URLs
    # -----------------------------
    run(
        f"cat {OUTPUT}/urls.txt {OUTPUT}/katana.txt 2>/dev/null "
        f"| sort -u > {OUTPUT}/all_urls.txt"
    )


    # -----------------------------
    # 8️⃣ Extract Parameters
    # -----------------------------
    if os.path.exists(f"{OUTPUT}/all_urls.txt"):

        run(
            f"grep '=' {OUTPUT}/all_urls.txt "
            f"| sort -u > {OUTPUT}/params.txt"
        )

    else:
        print("[-] all_urls.txt missing — skipping param extraction")


    print("\n[✓] Recon Completed\n")
