import argparse
import ctypes
import json
import logging
import os
import subprocess
import sys
import time
from datetime import date, datetime
from logging.handlers import RotatingFileHandler
from pathlib import Path

from plyer import notification


BASE_DIR = Path(__file__).resolve().parent
CONFIG_FILE = BASE_DIR / "config.json"
TASKS_FILE = BASE_DIR / "tasks.json"
LOG_FILE = BASE_DIR / "oxnotify.log"
PID_FILE = BASE_DIR / ".oxnotify.pid"
STOP_FILE = BASE_DIR / ".oxnotify.stop"

DEFAULT_CONFIG = {
    "app_name": "OXNotify",
    "version": "1.0.0",
    "title": "OXNotify",
    "timeout": 8,
    "check_interval": 2,
    "image": None
}

CONFIG_TYPES = {
    "title": str,
    "timeout": int,
    "check_interval": int,
    "image": str
}

REQUIRED_TASK_FIELDS = {
    "id", "message", "time", "enabled", "last_triggered"
}


def setup_logger():
    logger = logging.getLogger("oxnotify")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        handler = RotatingFileHandler(
            LOG_FILE,
            maxBytes=1_000_000,
            backupCount=3,
            encoding="utf-8"
        )
        handler.setFormatter(logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        ))
        logger.addHandler(handler)

    return logger


logger = setup_logger()


def save_json(path, data):
    temporary_path = path.with_suffix(path.suffix + ".tmp")

    with open(temporary_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    temporary_path.replace(path)


def load_json(path, default):
    if not path.exists():
        save_json(path, default)
        return default.copy() if isinstance(default, dict) else list(default)

    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, type(default)):
            raise ValueError("Unexpected JSON data type")

        return data

    except (json.JSONDecodeError, OSError, ValueError) as error:
        logger.error("Could not load %s: %s", path.name, error)
        raise RuntimeError(
            f"{path.name} is invalid. Check the log for details."
        ) from error


def load_config():
    config = load_json(CONFIG_FILE, DEFAULT_CONFIG)
    changed = False

    for key, value in DEFAULT_CONFIG.items():
        if key not in config:
            config[key] = value
            changed = True

    if not isinstance(config["title"], str) or not config["title"].strip():
        raise RuntimeError("config.json: title must be a non-empty string.")

    for key in ("timeout", "check_interval"):
        value = config[key]
        if isinstance(value, bool) or not isinstance(value, int) or value < 1:
            raise RuntimeError(
                f"config.json: {key} must be a positive integer."
            )

    image = config["image"]
    if image is not None and (not isinstance(image, str) or not image.strip()):
        raise RuntimeError("config.json: image must be a path or null.")

    if changed:
        save_json(CONFIG_FILE, config)

    return config


def validate_task(task):
    if not isinstance(task, dict) or not REQUIRED_TASK_FIELDS.issubset(task):
        raise RuntimeError("tasks.json contains an invalid task entry.")

    task_id = task["id"]
    if isinstance(task_id, bool) or not isinstance(task_id, int) or task_id < 1:
        raise RuntimeError("tasks.json contains an invalid task ID.")

    if not isinstance(task["message"], str) or not task["message"].strip():
        raise RuntimeError(f"Task {task_id}: message must not be empty.")

    try:
        datetime.strptime(task["time"], "%H:%M")
    except (TypeError, ValueError) as error:
        raise RuntimeError(
            f"Task {task_id}: time must use HH:MM format."
        ) from error

    if not isinstance(task["enabled"], bool):
        raise RuntimeError(f"Task {task_id}: enabled must be true or false.")

    last_triggered = task["last_triggered"]
    if last_triggered is not None:
        try:
            date.fromisoformat(last_triggered)
        except (TypeError, ValueError) as error:
            raise RuntimeError(
                f"Task {task_id}: last_triggered must be a date or null."
            ) from error


def load_tasks():
    tasks = load_json(TASKS_FILE, [])
    seen_ids = set()

    for task in tasks:
        validate_task(task)
        if task["id"] in seen_ids:
            raise RuntimeError("tasks.json contains duplicate task IDs.")
        seen_ids.add(task["id"])

    return tasks


def send_notification(title, message, timeout, image=None):
    options = {
        "app_name": DEFAULT_CONFIG["app_name"],
        "title": title,
        "message": message,
        "timeout": timeout
    }

    if image:
        image_path = Path(image).expanduser()

        if not image_path.is_file():
            logger.error("Notification image does not exist: %s", image_path)
            return False

        if image_path.suffix.lower() == ".ico":
            options["app_icon"] = str(image_path.resolve())
        else:
            logger.warning(
                "Plyer cannot reliably display this image format: %s",
                image_path.suffix
            )

    try:
        notification.notify(**options)
        logger.info("Notification sent: %s", title)
        return True
    except Exception:
        logger.exception("Notification delivery failed")
        return False


def validate_time(value):
    try:
        datetime.strptime(value, "%H:%M")
    except ValueError as error:
        raise argparse.ArgumentTypeError(
            "Time must use 24-hour HH:MM format."
        ) from error

    return value


def add_task(message, at):
    if not message.strip():
        raise RuntimeError("Task message must not be empty.")

    tasks = load_tasks()
    task_id = max((task["id"] for task in tasks), default=0) + 1

    tasks.append({
        "id": task_id,
        "message": message,
        "time": at,
        "enabled": True,
        "last_triggered": None
    })

    save_json(TASKS_FILE, tasks)
    logger.info("Task %s created for %s", task_id, at)
    print(f"Task {task_id} added.")


def list_tasks():
    tasks = load_tasks()

    if not tasks:
        print("No reminders have been added.")
        return

    print(f"{'ID':<5} {'TIME':<8} {'STATUS':<10} MESSAGE")
    print("-" * 65)

    for task in tasks:
        status = "enabled" if task["enabled"] else "disabled"
        print(
            f"{task['id']:<5} "
            f"{task['time']:<8} "
            f"{status:<10} "
            f"{task['message']}"
        )


def update_task_state(task_id, enabled):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["enabled"] = enabled
            save_json(TASKS_FILE, tasks)
            state = "enabled" if enabled else "disabled"
            logger.info("Task %s %s", task_id, state)
            print(f"Task {task_id} {state}.")
            return

    print(f"Task {task_id} was not found.")


def remove_task(task_id):
    tasks = load_tasks()
    remaining = [task for task in tasks if task["id"] != task_id]

    if len(remaining) == len(tasks):
        print(f"Task {task_id} was not found.")
        return

    save_json(TASKS_FILE, remaining)
    logger.info("Task %s removed", task_id)
    print(f"Task {task_id} removed.")


def edit_task(task_id, message=None, at=None):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            if message is not None:
                if not message.strip():
                    raise RuntimeError("Task message must not be empty.")
                task["message"] = message
            if at is not None:
                task["time"] = at

            save_json(TASKS_FILE, tasks)
            logger.info("Task %s updated", task_id)
            print(f"Task {task_id} updated.")
            return

    print(f"Task {task_id} was not found.")


def show_config():
    config = load_config()

    for key, value in config.items():
        print(f"{key}: {value}")


def set_config(key, raw_value):
    if key not in CONFIG_TYPES:
        print(f"Unknown setting: {key}")
        print("Available settings:", ", ".join(CONFIG_TYPES))
        return

    try:
        if key in {"timeout", "check_interval"}:
            value = int(raw_value)
            if value < 1:
                raise ValueError
        elif key == "image":
            if raw_value.lower() in {"none", "off"}:
                value = None
            else:
                image_path = Path(raw_value).expanduser()
                if not image_path.is_file():
                    print("Image file was not found.")
                    return
                value = str(image_path.resolve())
        else:
            value = raw_value
            if not value.strip():
                raise ValueError
    except ValueError:
        print(f"Invalid value for {key}.")
        return

    config = load_config()
    config[key] = value
    load_config_value_check(config)
    save_json(CONFIG_FILE, config)

    logger.info("Configuration updated: %s", key)
    print(f"{key} updated.")


def load_config_value_check(config):
    for key in ("timeout", "check_interval"):
        value = config[key]
        if isinstance(value, bool) or not isinstance(value, int) or value < 1:
            raise RuntimeError(f"{key} must be a positive integer.")


def reset_config():
    save_json(CONFIG_FILE, DEFAULT_CONFIG)
    logger.info("Configuration reset to defaults")
    print("Configuration reset.")


def read_pid():
    try:
        pid = int(PID_FILE.read_text(encoding="utf-8").strip())
        return pid if pid > 0 else None
    except (OSError, ValueError):
        return None


def process_is_running():
    pid = read_pid()
    if pid is None:
        return False

    if os.name == "nt":
        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        kernel32.OpenProcess.argtypes = (
            ctypes.c_uint32, ctypes.c_int, ctypes.c_uint32
        )
        kernel32.OpenProcess.restype = ctypes.c_void_p
        kernel32.CloseHandle.argtypes = (ctypes.c_void_p,)
        kernel32.CloseHandle.restype = ctypes.c_int

        handle = kernel32.OpenProcess(0x1000, False, pid)
        if handle:
            kernel32.CloseHandle(handle)
            return True

        return ctypes.get_last_error() == 5

    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    except OSError:
        return False


def start_service():
    if os.name != "nt":
        print("Background service mode is supported on Windows only.")
        return

    if process_is_running():
        print("OXNotify is already running.")
        return

    PID_FILE.unlink(missing_ok=True)
    STOP_FILE.unlink(missing_ok=True)

    creation_flags = (
        subprocess.DETACHED_PROCESS
        | subprocess.CREATE_NEW_PROCESS_GROUP
    )

    command = [
        sys.executable,
        str(Path(__file__).resolve()),
        "--_worker"
    ]

    try:
        process = subprocess.Popen(
            command,
            cwd=str(BASE_DIR),
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=creation_flags,
            close_fds=True
        )
    except OSError:
        logger.exception("Could not launch background service")
        print("Could not start OXNotify. Check oxnotify.log.")
        return

    for _ in range(40):
        time.sleep(0.1)

        if process_is_running():
            logger.info("Background service started with PID %s", process.pid)
            print(f"OXNotify started in the background. PID: {process.pid}")
            return

        if process.poll() is not None:
            break

    logger.error("Background service failed to initialize")
    print("OXNotify could not start. Check oxnotify.log.")


def stop_service():
    if not process_is_running():
        PID_FILE.unlink(missing_ok=True)
        STOP_FILE.unlink(missing_ok=True)
        print("OXNotify is not running.")
        return

    STOP_FILE.write_text("stop", encoding="utf-8")
    logger.info("Stop request sent")
    print("Stop request sent to OXNotify.")


def service_status():
    if process_is_running():
        print(f"OXNotify is running. PID: {read_pid()}")
    else:
        PID_FILE.unlink(missing_ok=True)
        print("OXNotify is stopped.")


def run_worker():
    if process_is_running():
        logger.warning("A service instance is already running")
        return 1

    STOP_FILE.unlink(missing_ok=True)
    PID_FILE.write_text(str(os.getpid()), encoding="utf-8")
    logger.info("Service loop started")

    try:
        while not STOP_FILE.exists():
            config = load_config()
            tasks = load_tasks()
            now = datetime.now()
            current_time = now.strftime("%H:%M")
            today = now.date().isoformat()
            changed = False

            for task in tasks:
                if not task["enabled"] or task["last_triggered"] == today:
                    continue

                # If Windows wakes late, send today's reminder instead of skipping it.
                if task["time"] > current_time:
                    continue

                sent = send_notification(
                    config["title"],
                    task["message"],
                    config["timeout"],
                    config["image"]
                )

                if sent:
                    task["last_triggered"] = today
                    changed = True
                    logger.info("Task %s triggered", task["id"])

            if changed:
                save_json(TASKS_FILE, tasks)

            time.sleep(config["check_interval"])

    except Exception:
        logger.exception("Service stopped because of an unexpected error")
        return 1

    finally:
        PID_FILE.unlink(missing_ok=True)
        STOP_FILE.unlink(missing_ok=True)
        logger.info("Service stopped")

    return 0


def create_parser():
    parser = argparse.ArgumentParser(
        prog="OXNotify",
        description="Windows desktop reminders and notifications."
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"OXNotify {DEFAULT_CONFIG['version']}"
    )

    service = parser.add_mutually_exclusive_group()
    service.add_argument("--start", action="store_true")
    service.add_argument("--stop", action="store_true")
    service.add_argument("--status", action="store_true")
    parser.add_argument("--_worker", action="store_true", help=argparse.SUPPRESS)

    parser.add_argument("--notify", action="store_true")
    parser.add_argument("--title")
    parser.add_argument("--message")
    parser.add_argument("--timeout", type=int)
    parser.add_argument("--image")

    parser.add_argument("--task-add", metavar="MESSAGE")
    parser.add_argument("--at", type=validate_time)
    parser.add_argument("--task-list", action="store_true")
    parser.add_argument("--task-remove", type=int, metavar="ID")
    parser.add_argument("--task-enable", type=int, metavar="ID")
    parser.add_argument("--task-disable", type=int, metavar="ID")
    parser.add_argument("--task-edit", type=int, metavar="ID")
    parser.add_argument("--new-message")
    parser.add_argument("--new-time", type=validate_time)

    parser.add_argument("--config-show", action="store_true")
    parser.add_argument("--set", nargs=2, metavar=("KEY", "VALUE"))
    parser.add_argument("--config-reset", action="store_true")

    return parser


def main():
    parser = create_parser()
    args = parser.parse_args()

    if args._worker:
        return run_worker()

    try:
        if args.start:
            start_service()
        elif args.stop:
            stop_service()
        elif args.status:
            service_status()
        elif args.notify:
            if not args.message:
                parser.error("--notify requires --message")

            config = load_config()
            timeout = args.timeout if args.timeout is not None else config["timeout"]

            if timeout < 1:
                parser.error("--timeout must be greater than zero")

            send_notification(
                args.title or config["title"],
                args.message,
                timeout,
                args.image or config["image"]
            )
        elif args.task_add is not None:
            if args.at is None:
                parser.error("--task-add requires --at HH:MM")
            add_task(args.task_add, args.at)
        elif args.task_list:
            list_tasks()
        elif args.task_remove is not None:
            remove_task(args.task_remove)
        elif args.task_enable is not None:
            update_task_state(args.task_enable, True)
        elif args.task_disable is not None:
            update_task_state(args.task_disable, False)
        elif args.task_edit is not None:
            if args.new_message is None and args.new_time is None:
                parser.error("--task-edit requires --new-message and/or --new-time")
            edit_task(args.task_edit, args.new_message, args.new_time)
        elif args.config_show:
            show_config()
        elif args.set:
            set_config(*args.set)
        elif args.config_reset:
            reset_config()
        else:
            parser.print_help()

    except (RuntimeError, OSError) as error:
        logger.exception("Command failed")
        print(f"Error: {error}")
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
