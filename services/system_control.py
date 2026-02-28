# services/system_control.py
"""
System hardware control — brightness, Bluetooth, location service, screenshots.
"""

import platform
import subprocess
import os
from typing import Optional, Tuple

# 3rd party libraries (install via pip if missing)
try:
    import screen_brightness_control as sbc
except Exception:
    sbc = None

try:
    from PIL import ImageGrab
except Exception:
    ImageGrab = None


def _ensure_windows():
    if platform.system().lower() != "windows":
        raise EnvironmentError("This module currently supports Windows only.")


# --------------------------
# Brightness functions
# --------------------------
def set_brightness_percent(percent: int) -> bool:
    """
    Set screen brightness to *percent* (0-100).
    Returns True on success, False on failure.
    Requires ``screen_brightness_control`` to be installed.
    """
    _ensure_windows()
    try:
        p = max(0, min(100, int(percent)))
        if sbc is None:
            print("screen_brightness_control not installed. Install with: pip install screen-brightness-control")
            return False
        sbc.set_brightness(p)
        return True
    except Exception as e:
        print(f"Error setting brightness: {e}")
        return False


# --------------------------
# PowerShell helper
# --------------------------
def _run_powershell(cmd: str, as_admin: bool = False) -> subprocess.CompletedProcess:
    """Run a PowerShell command and return the CompletedProcess."""
    full_cmd = ["powershell", "-NoProfile", "-Command", cmd]
    return subprocess.run(full_cmd, capture_output=True, text=True)


# --------------------------
# Bluetooth toggle
# --------------------------
def toggle_bluetooth(turn_on: bool) -> bool:
    """
    Enable or disable Bluetooth adapters via PowerShell's Get-PnpDevice.
    Requires admin privileges.
    """
    _ensure_windows()
    try:
        if turn_on:
            cmd = (
                "Get-PnpDevice -Class Bluetooth | "
                "Where-Object {$_.Status -ne 'OK'} | "
                "ForEach-Object {Enable-PnpDevice -InstanceId $_.InstanceId -Confirm:$false}"
            )
        else:
            cmd = (
                "Get-PnpDevice -Class Bluetooth | "
                "Where-Object {$_.Status -eq 'OK'} | "
                "ForEach-Object {Disable-PnpDevice -InstanceId $_.InstanceId -Confirm:$false}"
            )

        res = _run_powershell(cmd)
        if res.returncode == 0:
            return True
        else:
            print("PowerShell returned non-zero code for PnPDevice method.")
            print("stderr:", res.stderr.strip())
            return False
    except Exception as e:
        print(f"Error toggling Bluetooth: {e}")
        return False


# --------------------------
# Location service toggle
# --------------------------
def toggle_location_service(turn_on: bool) -> bool:
    """
    Start or stop the Windows Location Service (lfsvc).
    Requires admin privileges.
    """
    _ensure_windows()
    try:
        service_name = "lfsvc"
        if turn_on:
            cmd = f"Start-Service -Name {service_name} -ErrorAction SilentlyContinue; Set-Service -Name {service_name} -StartupType Automatic"
        else:
            cmd = f"Stop-Service -Name {service_name} -Force -ErrorAction SilentlyContinue; Set-Service -Name {service_name} -StartupType Disabled"
        res = _run_powershell(cmd)
        if res.returncode == 0:
            return True
        else:
            print("PowerShell returned non-zero code for location service toggle.")
            print("stderr:", res.stderr.strip())
            return False
    except Exception as e:
        print(f"Error toggling Location service: {e}")
        return False


# --------------------------
# Screen snip (screenshot)
# --------------------------
def take_screensnip(save_path: str = "snip.png", region: Optional[Tuple[int, int, int, int]] = None) -> bool:
    """
    Capture the screen (or a region) and save to *save_path*.
    Returns True on success.
    """
    _ensure_windows()
    if ImageGrab is None:
        print("Pillow (PIL) ImageGrab not available. Install Pillow: pip install pillow")
        return False
    try:
        if region:
            bbox = tuple(map(int, region))
            img = ImageGrab.grab(bbox=bbox)
        else:
            img = ImageGrab.grab()
        img.save(save_path)
        print(f"Saved snip to {os.path.abspath(save_path)}")
        return True
    except Exception as e:
        print(f"Error taking screensnip: {e}")
        return False
