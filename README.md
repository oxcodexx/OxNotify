 <div align="center">

<img src="https://capsule-render.vercel.app/api?type=cylinder&height=260&color=0:050816,25:14213D,55:5A189A,80:7B2CBF,100:00C6FF&text=ム%20OXNOTIFY&fontSize=76&fontColor=FFFFFF&fontAlignY=50&animation=twinkling&stroke=00C6FF&strokeWidth=2" width="100%" alt="ム OXNOTIFY 3D header">

<br>

### A lightweight reminder service built with Python.

**Schedule tasks. Manage reminders. Stay on track.**

<br>

<img src="https://img.shields.io/badge/PYTHON-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/PLATFORM-WINDOWS-0078D4?style=for-the-badge&logo=windows&logoColor=white" alt="Windows">
<img src="https://img.shields.io/badge/INTERFACE-CLI-7F00FF?style=for-the-badge&logo=windows-terminal&logoColor=white" alt="CLI">
<img src="https://img.shields.io/badge/LICENSE-MIT-00B894?style=for-the-badge&logo=opensourceinitiative&logoColor=white" alt="MIT License">

<br><br>

<a href="https://github.com/oxcodexx/OxNotify">
<img src="https://img.shields.io/badge/EXPLORE_THE_REPOSITORY-111827?style=for-the-badge&logo=github&logoColor=white" alt="Explore Repository">
</a>

<br><br>

<a href="#features"><strong>FEATURES</strong></a> &nbsp; 〄 &nbsp;
<a href="#installation"><strong>INSTALLATION</strong></a> &nbsp; ⎙ &nbsp;
<a href="#usage"><strong>USAGE</strong></a> &nbsp; ⤹🜲›  &nbsp;
<a href="#configuration"><strong>CONFIGURATION</strong></a> &nbsp;  ☕︎ &nbsp;
<a href="#support"><strong>SUPPORT</strong></a>

</div>

---

## Overview

**OxNotify** is a Windows-based reminder and desktop notification utility developed in Python.

It runs a background service that checks scheduled reminders and sends desktop notifications when they become due.

The application is controlled through a simple command-line interface, keeping reminder management straightforward and efficient.

<a id="features"></a>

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

<a id="installation"></a>

## Installation

### Requirements

- **Windows 10 / 11**
- **Python 3.12 or newer**
- **pip**

### 1. Clone the repository

```bash
git clone https://github.com/oxcodexx/OxNotify.git
cd OxNotify
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Launch OxNotify

Use the included Windows batch launcher:

```cmd
oxnotify.bat --help
```

If the project directory is added to your Windows PATH, you can also run:

```cmd
oxnotify --help
```

<a id="usage"></a>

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

<a id="configuration"></a>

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

<div align="center">

## ☕ Support the Developer

<br>

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=900&size=34&duration=2000&pause=800&color=FF6B6B&center=true&vCenter=true&width=800&height=75&lines=BUY+THE+DEV+A+COFFEE" alt="Buy the dev a coffee">

<br>

<img src="https://capsule-render.vercel.app/api?type=cylinder&height=115&color=0:FF6B6B,35:FF8E53,70:7F00FF,100:00C6FF&text=ム%20OX&fontSize=48&fontColor=FFFFFF&fontAlignY=50&animation=twinkling&stroke=FFFFFF&strokeWidth=1" width="75%" alt="3D OX symbol">

<br>

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=900&size=25&duration=2400&pause=900&color=00C6FF&center=true&vCenter=true&width=800&height=65&lines=SUPPORT+INDEPENDENT+DEVELOPMENT" alt="Support independent development">

<br><br>

<a href="https://github.com/oxcodexx/OxNotify/issues">
<img src="https://img.shields.io/badge/FIND_AN_ISSUE-161B22?style=for-the-badge&logo=github&logoColor=white" alt="Report an Issue">
</a>

</div>

---

## License

**OxNotify** is released under the **MIT License**.

See [`LICENSE`](LICENSE) for details.

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=rect&height=4&color=0:00C6FF,50:7F00FF,100:FF00CC" width="100%" alt="Gradient divider">

<br><br>

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=800&size=20&duration=2500&pause=1000&color=58A6FF&center=true&vCenter=true&width=500&height=40&lines=BUILT+WITH+PYTHON;MADE+BY+OMNEX" alt="Made by OmneX">

**[ム OmneX](https://github.com/oxcodexx)**

</div>
