"""
Per-operating-system workarounds. Everything here is best-effort: if a call
isn't available Sleight carries on without it.
"""
from __future__ import annotations

import sys

_mac_root = None
_mac_activity = None


def keep_running_in_background():
    """Sleight is normally *behind* your DAW, and both Windows and macOS slow
    down programs whose window isn't in front. Ask them not to."""
    try:
        if sys.platform == "win32":
            _windows_no_throttling()
        elif sys.platform == "darwin":
            _mac_no_app_nap()
    except Exception as e:
        print(f"(couldn't turn off background throttling: {e})")


def _windows_no_throttling():
    import ctypes
    from ctypes import wintypes

    class PowerThrottling(ctypes.Structure):
        _fields_ = [("Version", wintypes.ULONG),
                    ("ControlMask", wintypes.ULONG),
                    ("StateMask", wintypes.ULONG)]

    k = ctypes.WinDLL("kernel32", use_last_error=True)
    k.GetCurrentProcess.restype = wintypes.HANDLE
    k.SetProcessInformation.argtypes = [wintypes.HANDLE, ctypes.c_int,
                                        ctypes.c_void_p, wintypes.DWORD]
    k.SetPriorityClass.argtypes = [wintypes.HANDLE, wintypes.DWORD]
    me = k.GetCurrentProcess()

    # 0x1 = execution-speed throttling (EcoQoS), 0x4 = "ignore timer resolution"
    # (Windows 11). StateMask 0 switches both off. Windows 10 rejects 0x4, so
    # fall back to 0x1 on its own.
    for mask in (0x1 | 0x4, 0x1):
        state = PowerThrottling(1, mask, 0)
        if k.SetProcessInformation(me, 4, ctypes.byref(state), ctypes.sizeof(state)):
            break
    k.SetPriorityClass(me, 0x8000)          # ABOVE_NORMAL_PRIORITY_CLASS
    ctypes.windll.winmm.timeBeginPeriod(1)  # released when the process exits


def _mac_no_app_nap():
    global _mac_activity
    from Foundation import NSProcessInfo     # pyobjc-framework-Cocoa

    # NSActivityUserInitiated | NSActivityLatencyCritical
    _mac_activity = NSProcessInfo.processInfo().beginActivityWithOptions_reason_(
        0x00FFFFFF | 0xFF00000000, "live MIDI expression")


def mac_root():
    """macOS only: the hidden Tk root, created once and before any OpenCV
    window - the other way round, Tk crashes inside Cocoa. None elsewhere."""
    global _mac_root
    if sys.platform != "darwin":
        return None
    if _mac_root is not None:
        try:
            _mac_root.winfo_exists()
            return _mac_root
        except Exception:
            _mac_root = None
    import tkinter as tk
    _mac_root = tk.Tk()
    _mac_root.withdraw()
    return _mac_root
