 <div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&height=230&color=0:00C6FF,50:7F00FF,100:FF00CC&text=OXNOTIFY&fontSize=72&fontColor=FFFFFF&fontAlignY=42&desc=WINDOWS%20REMINDER%20%26%20NOTIFICATION%20UTILITY&descSize=16&descAlignY=63&animation=twinkling&stroke=FFFFFF&strokeWidth=1" width="100%" alt="OxNotify gradient banner">

<br>

<strong>A lightweight reminder service built with Python.</strong>

<br>

<strong>Schedule tasks. Manage reminders. Stay on track.</strong>

<br><br>

<img src="https://img.shields.io/badge/PYTHON-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/PLATFORM-WINDOWS-0078D4?style=for-the-badge&logo=windows&logoColor=white" alt="Windows">
<img src="https://img.shields.io/badge/INTERFACE-CLI-7F00FF?style=for-the-badge&logo=windows-terminal&logoColor=white" alt="CLI">
<img src="https://img.shields.io/badge/LICENSE-MIT-00B894?style=for-the-badge&logo=opensourceinitiative&logoColor=white" alt="MIT License">

<br><br>

<a href="https://github.com/oxcodexx/OxNotify">
<img src="https://img.shields.io/badge/EXPLORE%20THE%20REPOSITORY-111827?style=for-the-badge&logo=github&logoColor=white" alt="Explore Repository">
</a>

<br><br>

<a href="#features"><strong>Features</strong></a> &nbsp; ◆ &nbsp;
<a href="#installation"><strong>Installation</strong></a> &nbsp; ◆ &nbsp;
<a href="#usage"><strong>Usage</strong></a> &nbsp; ◆ &nbsp;
<a href="#configuration"><strong>Configuration</strong></a> &nbsp; ◆ &nbsp;
<a href="#support"><strong>Support</strong></a>

</div>

---

## Overview

**OxNotify** is a Windows-based reminder and desktop notification utility developed in Python.

It runs a background service that checks scheduled reminders and sends desktop notifications when they become due.

The entire application is controlled through a simple command-line interface, keeping reminder management straightforward and efficient.

## Features

<table>
<tr>
<td width="50%" valign="top">

<h3>⌚ Task Management</h3>

Add, edit, list and remove reminders. Enable or disable individual tasks whenever needed.

</td>
<td width="50%" valign="top">

<h3>◷ Daily Scheduling</h3>

Schedule reminders using a 24-hour time format with daily trigger tracking.

</td>
</tr>
<tr>
<td width="50%" valign="top">

<h3>⚙ Background Service</h3>

Run the reminder checker independently of the terminal.

</td>
<td width="50%" valign="top">

<h3>▣ Desktop Notifications</h3>

Receive Windows desktop notifications when scheduled reminders are due.

</td>
</tr>
<tr>
<td width="50%" valign="top">

<h3>⌘ Configuration</h3>

Manage application settings through a local JSON configuration file.

</td>
<td width="50%" valign="top">

<h3>▤ Logging</h3>

Keep track of application activity through rotating log files.

</td>
</tr>
</table>

## Installation

### Requirements

- **Windows 10 / 11**
- **Python 3.12 or newer**
- **pip**

### Clone the repository

```bash
git clone https://github.com/oxcodexx/OxNotify.git
cd OxNotify
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Launch OxNotify

Use the included Windows batch launcher:

```cmd
oxnotify.bat --help
```

If the project directory is added to your Windows PATH, you can also run:

```cmd
oxnotify --help
```

## Usage

All commands below use the included `oxnotify.bat` launcher.

### Service Management

| Command | Description |
|:--|:--|
| `oxnotify.bat --start` | Start the background service |
| `oxnotify.bat --stop` | Stop the background service |
| `oxnotify.bat --status` | Check service status |

### Desktop Notification

```cmd
oxnotify.bat --notify --title "OxNotify" --message "Hello!"
```

### Task Management

**Add a reminder**

```cmd
oxnotify.bat --task-add "Study Python" --at 19:30
```

**List reminders**

```cmd
oxnotify.bat --task-list
```

**Edit a reminder**

```cmd
oxnotify.bat --task-edit 1 --message "Practice Python" --at 20:00
```

**Remove a reminder**

```cmd
oxnotify.bat --task-remove 1
```

**Enable or disable a reminder**

```cmd
oxnotify.bat --task-enable 1
oxnotify.bat --task-disable 1
```

**View all available options**

```cmd
oxnotify.bat --help
```

## Configuration

OxNotify stores its configuration and reminder data locally.

| File | Purpose |
|:--|:--|
| `config.json` | Application and notification settings |
| `tasks.json` | Scheduled reminder data |
| `oxnotify.log` | Application logs |

Settings can be modified through the configuration file and supported command-line options.

## Project Structure

```text
OxNotify/
│
├── main.py
├── oxnotify.bat
├── config.json
├── tasks.json
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## Dependencies

OxNotify uses Python and the following external library:

- [Python](https://www.python.org/)
- [Plyer](https://github.com/kivy/plyer)

---

<a id="support"></a>

## ☕︎ Support the Developer

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=900&size=30&duration=2200&pause=700&color=FF6B6B&center=true&vCenter=true&width=600&height=65&lines=BUY+THE+DEV+A+COFFEE;SUPPORT+INDEPENDENT+DEVELOPMENT;KEEP+BUILDING.+KEEP+CREATING." alt="Buy the dev a coffee">

<br><br>

<strong>Found a bug or have an idea?</strong>

<br><br>

<a href="https://github.com/oxcodexx/OxNotify/issues">
<img src="https://img.shields.io/badge/OPEN%20AN%20ISSUE-161B22?style=for-the-badge&logo=github&logoColor=white" alt="Open an Issue">
</a>

</div>

---

## License

**OxNotify** is released under the **MIT License**.

See [`LICENSE`](LICENSE) for details.

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=rect&height=3&color=0:00C6FF,50:7F00FF,100:FF00CC" width="100%" alt="Gradient divider">

<br><br>

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=900&size=22&duration=2500&pause=900&color=00C6FF&center=true&vCenter=true&width=550&height=45&lines=BUILT+WITH+PYTHON;ENGINEERED+BY+OMNEX;SIMPLE+TOOLS.+USEFUL+SOLUTIONS." alt="Built with Python by OmneX">

<br>

<strong><a href="https://github.com/oxcodexx">OmneX</a></strong>

<br><br>

<sub><strong>Simple tools. Useful solutions.</strong></sub>

<br><br>

<a href="#top"><strong>BACK TO TOP ↑</strong></a>

</div>
