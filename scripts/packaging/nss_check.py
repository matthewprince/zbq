#!/usr/bin/env python3
"""Initialise NSS the way Qt WebEngine does, from an extracted AppImage's own libraries, on whatever host this
runs on. Chromium aborts the moment a web view starts when this fails (GitHub #8: the bundled libnssutil3 met a
newer host libsoftokn3). Exit 0 when NSS initialises.  nss_check.py <AppDir>/usr/lib"""
import ctypes, os, sys

lib = sys.argv[1]
nss = ctypes.CDLL(os.path.join(lib, "libnss3.so"), mode=ctypes.RTLD_GLOBAL)
nss.NSS_NoDB_Init.argtypes = [ctypes.c_char_p]
rv = nss.NSS_NoDB_Init(None)
if rv != 0:
    err = ctypes.CDLL(os.path.join(lib, "libnspr4.so")).PR_GetError()
    print("NSS init FAILED (PR error %d): the host loaded NSS modules that do not match the bundled NSS" % err)
    sys.exit(1)
print("NSS init ok")
