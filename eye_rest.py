#!/usr/bin/env python3
"""Minimal eye-rest app: blank screen for 20s every 20 minutes."""

import argparse
import os
import subprocess
import sys
import time

os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "1")

BLANK_MS = 20_000
INTERVAL_MS = 20 * 60 * 1000
KILL_BUFFER_S = 5


def run_overlay(duration_ms: int) -> None:
    """Child process: show black overlay. Must always exit cleanly."""
    import signal

    def _exit_now(_signum: int, _frame: object) -> None:
        raise SystemExit(0)

    signal.signal(signal.SIGTERM, _exit_now)
    signal.signal(signal.SIGINT, _exit_now)

    try:
        import pygame
    except ImportError:
        return

    pygame.init()
    try:
        info = pygame.display.Info()
        screen = pygame.display.set_mode(
            (info.current_w, info.current_h),
            pygame.NOFRAME,
        )
        screen.fill((0, 0, 0))
        pygame.display.flip()

        end = time.monotonic() + duration_ms / 1000
        clock = pygame.time.Clock()

        while time.monotonic() < end:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                if event.type == pygame.KEYDOWN:
                    return
                if event.type == pygame.MOUSEBUTTONDOWN:
                    return
            clock.tick(60)
    finally:
        try:
            pygame.display.quit()
        except Exception:
            pass
        try:
            pygame.quit()
        except Exception:
            pass


def show_blank(duration_ms: int) -> None:
    """Spawn an isolated overlay process; force-kill if it hangs."""
    proc = subprocess.Popen(
        [sys.executable, os.path.abspath(__file__), "--overlay", str(duration_ms)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    timeout = duration_ms / 1000 + KILL_BUFFER_S
    try:
        proc.wait(timeout=timeout)
    except subprocess.TimeoutExpired:
        proc.kill()
        proc.wait()


def scheduler(interval_ms: int, blank_ms: int, start_delay_ms: int) -> None:
    time.sleep(start_delay_ms / 1000)
    while True:
        show_blank(blank_ms)
        time.sleep(interval_ms / 1000)


def main() -> None:
    parser = argparse.ArgumentParser(description="Blank the screen periodically for eye rest.")
    parser.add_argument("--overlay", type=int, metavar="MS", help=argparse.SUPPRESS)
    parser.add_argument(
        "--test",
        action="store_true",
        help="Quick test: blank after 3s, lasts 3s, repeats every 60s.",
    )
    parser.add_argument(
        "--interval",
        type=int,
        default=INTERVAL_MS,
        metavar="MS",
        help="Milliseconds between blank screens (default: 1200000 = 20 min).",
    )
    parser.add_argument(
        "--blank",
        type=int,
        default=BLANK_MS,
        metavar="MS",
        help="Milliseconds to keep screen blank (default: 20000 = 20 s).",
    )
    args = parser.parse_args()

    if args.overlay is not None:
        run_overlay(args.overlay)
        return

    try:
        import pygame  # noqa: F401
    except ImportError:
        print("pygame is required: pip install pygame", file=sys.stderr)
        sys.exit(1)

    if args.test:
        start_delay = 3_000
        blank_ms = 3_000
        interval_ms = 60_000
    else:
        start_delay = args.interval
        blank_ms = args.blank
        interval_ms = args.interval

    try:
        scheduler(interval_ms, blank_ms, start_delay)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
