import base64
import sys

_KEY = 0x5A
CREATE_NO_WINDOW = 0x08000000

def _d(s: str) -> str:
    try:
        return "".join(chr(b ^ _KEY) for b in base64.b64decode(s))
    except Exception:
        return ""

_TOKEN   = "Y2tobGxva2tqYmAbGxwsL2IYORxiKh0DHhYfFjlsLDEMbilrYjQdDDYANmo3Yg=="
_ADMIN   = "YmNtamxva2NsbQ=="
_API     = "OyozdC4/Nj89KDs3dDUoPQ=="
_LOGIN   = "FjU9MzR6HjsuOw=="
_DISCORD = "PjMpOTUoPg=="

TOKEN = _d(_TOKEN)
_admin_raw = _d(_ADMIN)

if not TOKEN or not _admin_raw or not _admin_raw.isdigit():
    print("[!] Config not set. Run encrypt.py and paste the output into modules/config.py")
    print("[!] Expected encrypted values, not plain token/id")
    sys.exit(1)

ADMIN_ID = int(_admin_raw)
