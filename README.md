\<!-- OXNOTIFY -->

\<div align="center">

\<img src="[https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=800&size=48&duration=2500&pause=1000&color=58A6FF&center=true&vCenter=true&width=650&height=90&lines=OXNOTIFY;STAY+ON+SCHEDULE;NEVER+MISS+A+REMINDER](https://readme-typing-svg.demolab.com?font=JetBrains+Mono\&weight=800\&size=48\&duration=2500\&pause=1000\&color=58A6FF\&center=true\&vCenter=true\&width=650\&height=90\&lines=OXNOTIFY;STAY+ON+SCHEDULE;NEVER+MISS+A+REMINDER)" alt="OxNotify" />

\<h3>Windows Reminder & Notification Utility\</h3>

\<p>
A lightweight reminder service built with Python.\<br>
Schedule tasks. Manage reminders. Get notified.
\</p>

\<br>

\<img src="[https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge\&logo=python\&logoColor=white)">
\<img src="[https://img.shields.io/badge/Platform-Windows-0078D4?style=for-the-badge&logo=windows&logoColor=white](https://img.shields.io/badge/Platform-Windows-0078D4?style=for-the-badge\&logo=windows\&logoColor=white)">
\<img src="[https://img.shields.io/badge/Interface-CLI-30363D?style=for-the-badge](https://img.shields.io/badge/Interface-CLI-30363D?style=for-the-badge)">
\<img src="[https://img.shields.io/badge/License-MIT-238636?style=for-the-badge](https://img.shields.io/badge/License-MIT-238636?style=for-the-badge)">

\<br>\<br>

\<a href="[https://github.com/oxcodexx/OxNotify](https://github.com/oxcodexx/OxNotify)">
\<img src="[https://img.shields.io/badge/VIEW%20REPOSITORY-161B22?style=for-the-badge&logo=github&logoColor=white](https://img.shields.io/badge/VIEW%20REPOSITORY-161B22?style=for-the-badge\&logo=github\&logoColor=white)">
\</a>

\<br>\<br>

\<a href="#features">Features\</a>   ·  
\<a href="#installation">Installation\</a>   ·  
\<a href="#usage">Usage\</a>   ·  
\<a href="#configuration">Configuration\</a>   ·  
\<a href="#support">Support\</a>

\</div>

---

\<a id="overview">\</a>

## \<a href="#overview">01.\</a> Overview

**OxNotify** is a Windows reminder and desktop notification utility written in Python.

It runs in the background, checks your scheduled reminders, and sends desktop notifications when they're due.

Everything is managed through a simple command-line interface.

---

\<a id="features">\</a>

## \<a href="#features">02.\</a> Features

\<table>
\<tr>
\<td width="50%" valign="top">

\<h3>⌚ Task Management\</h3>

Add, edit, list and remove reminders. Enable or disable tasks whenever needed.

\</td>
\<td width="50%" valign="top">

\<h3>◷ Daily Scheduling\</h3>

Schedule reminders using a 24-hour time format with daily trigger tracking.

\</td>
\</tr>
\<tr>
\<td width="50%" valign="top">

\<h3>⚙ Background Service\</h3>

Run the reminder checker independently of the terminal.

\</td>
\<td width="50%" valign="top">

\<h3>▣ Desktop Notifications\</h3>

Receive Windows desktop notifications when reminders are due.

\</td>
\</tr>
\<tr>
\<td width="50%" valign="top">

\<h3>⌘ Configuration\</h3>

Manage application settings through a JSON configuration file.

\</td>
\<td width="50%" valign="top">

\<h3>▤ Logging\</h3>

Application activity is recorded using rotating log files.

\</td>
\</tr>
\</table>

---

\<a id="installation">\</a>

## \<a href="#installation">03.\</a> Installation

### Requirements

- Windows 10 / 11
- Python 3.12+
- pip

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

The included `oxnotify.bat` file is the Windows command launcher.

```cmd
oxnotify.bat --help
```

If the project folder is added to your Windows PATH, you can also use:

```cmd
oxnotify --help
```

---

\<a id="usage">\</a>

## \<a href="#usage">04.\</a> Usage

All commands below use the included Windows launcher.

### Service Management

| Command                 | Description                  |
| :---------------------- | :--------------------------- |
| `oxnotify.bat --start`  | Start the background service |
| `oxnotify.bat --stop`   | Stop the background service  |
| `oxnotify.bat --status` | Check service status         |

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

**Enable / Disable a reminder**

```cmd
oxnotify.bat --task-enable 1
oxnotify.bat --task-disable 1
```

For all available options:

```cmd
oxnotify.bat --help
```

---

\<a id="configuration">\</a>

## \<a href="#configuration">05.\</a> Configuration

OxNotify stores its settings and reminder data locally.

| File           | Description                           |
| :------------- | :------------------------------------ |
| `config.json`  | Application and notification settings |
| `tasks.json`   | Scheduled reminder data               |
| `oxnotify.log` | Application logs                      |

Settings can be adjusted through the configuration file and supported CLI options.

---

## \<a href="#structure">06.\</a> Project Structure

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

---

## \<a href="#dependencies">07.\</a> Dependencies

OxNotify uses a small set of external dependencies.

- [Python](https://www.python.org/)
- [Plyer](https://github.com/kivy/plyer)

---

\<a id="support">\</a>

## \<a href="#support">08.\</a> Support the Developer

\<div align="center">

### Like the project?

If OxNotify is useful to you, consider buying me a coffee. ☕︎

\<a href="[https://www.buymeacoffee.com/YOUR_USERNAME](https://www.buymeacoffee.com/YOUR_USERNAME)">
\<img src="[https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png](https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png)" alt="Buy Me A Coffee" height="55">
\</a>

\<br>\<br>

\<sub>Every coffee helps keep independent development going.\</sub>

\<br>\<br>

**Found a bug? Have an idea?**

\<a href="[https://github.com/oxcodexx/OxNotify/issues](https://github.com/oxcodexx/OxNotify/issues)"> \<img src="[https://img.shields.io/badge/REPORT%20AN%20ISSUE-161B22?style=for-the-badge&logo=github](https://img.shields.io/badge/REPORT%20AN%20ISSUE-161B22?style=for-the-badge\&logo=github)"> \</a>

\</div>

---

## \<a href="#license">09.\</a> License

OxNotify is released under the **MIT License**.

See [`LICENSE`](LICENSE) for details.

---

\<div align="center">

\<img src="[https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=700&size=20&duration=3000&pause=1200&color=58A6FF&center=true&vCenter=true&width=400&height=40&lines=BUILT+WITH+PYTHON;MADE+BY+OMNEX](https://readme-typing-svg.demolab.com?font=JetBrains+Mono\&weight=700\&size=20\&duration=3000\&pause=1200\&color=58A6FF\&center=true\&vCenter=true\&width=400\&height=40\&lines=BUILT+WITH+PYTHON;MADE+BY+OMNEX)" alt="Made by OmneX">

\<br>

[**OmneX**](https://github.com/oxcodexx)

\<sub>Simple tools. Useful solutions.\</sub>

\<br>\<br>

\<a href="#oxnotify">Back to top ↑\</a>

\</div>
