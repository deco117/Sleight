"""
Runs the real main loop with a fake camera for 60 frames: tracking, drawing,
windows and key handling, with no webcam or MIDI needed. Used by the build.

    python tools/smoke_test.py
"""
import pathlib
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import cv2
import numpy as np

import platform_tweaks

platform_tweaks.keep_running_in_background()
platform_tweaks.mac_root()

import calibration
import config
import main


class FakeCamera:
    frames = 0

    def read(self):
        self.frames += 1
        return True, np.zeros((720, 1280, 3), np.uint8)

    def release(self):
        pass


count = [0]
real_wait_key = cv2.waitKey


def wait_key(delay):
    real_wait_key(delay)
    count[0] += 1
    return ord("q") if count[0] >= 60 else 255


with tempfile.TemporaryDirectory() as tmp:
    main.CALIBRATION_PATH = pathlib.Path(tmp) / "calibration.json"
    calibration.Calibration(np.eye(3, dtype=np.float32), (1280, 720)).save(main.CALIBRATION_PATH)
    main._open_camera = lambda cfg: FakeCamera()
    cv2.waitKey = wait_key
    cfg = config.Config()
    cfg.write_ump_log = False
    for view in ("full", "plain", "none"):
        count[0] = 0
        main.run(cfg, dry_run=True, view=view)
        assert count[0] >= 60, f"{view}: main loop stopped after {count[0]} frames"
        print(f"smoke test OK: view={view}")
