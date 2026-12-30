import ctypes
import subprocess
import sys


class Throttling(ctypes.Structure):
    _fields_ = [("version", ctypes.c_ulong), ("control", ctypes.c_ulong), ("state", ctypes.c_ulong)]


process = subprocess.Popen(sys.argv[1:])
kernel = ctypes.WinDLL("kernel32", use_last_error=True)
kernel.SetProcessInformation.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p, ctypes.c_ulong]
state = Throttling(1, 5, 0)
done = kernel.SetProcessInformation(int(process._handle), 4, ctypes.byref(state), ctypes.sizeof(state))
print("timer throttling off:", bool(done), flush=True)
sys.exit(process.wait())
