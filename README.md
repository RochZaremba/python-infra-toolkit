# python-infra-toolkit — disk_report

A simple CLI tool for checking disk usage and generating human-readable reports.
Part of the **python-infra-toolkit** project focused on building practical infrastructure utilities in Python.

---

## 📌 Features

* Check disk usage for any given path
* Display total, used, and free space
* Show usage percentage
* Configurable warning and critical thresholds
* Clear status output: `OK`, `WARNING`, `CRITICAL`
* Optional export to `health_report.md`
* Designed to be testable (pytest-friendly functions)

---

## 🚀 Usage

Run the script from terminal:

```bash
python disk_report.py --path /home --warning 80 --critical 90
```

### Arguments

| Argument     | Description                       | Default |
| ------------ | --------------------------------- | ------- |
| `--path`     | Path to check (e.g. `/`, `/home`) | `/`     |
| `--warning`  | Warning threshold (%)             | `80`    |
| `--critical` | Critical threshold (%)            | `90`    |
| `--output`   | Optional output file (e.g. `.md`) | none    |

---

## 📊 Example Output

```text
Disk report for: /home

Total: 500 GB
Used: 372 GB
Free: 128 GB
Usage: 74.4%

Status: OK
```

---

## 🧠 How it works

* Uses Python's built-in `shutil.disk_usage()` to retrieve disk stats
* Calculates percentage usage
* Compares usage against thresholds
* Formats output for CLI or Markdown report

---

## 🧪 Testing

The project is designed with testability in mind.

Run tests:

```bash
pytest
```

Tested components include:

* byte formatting
* usage percentage logic
* status classification (`OK / WARNING / CRITICAL`)

---

## 📁 Project structure (current scope)

```text
python-infra-toolkit/
├── disk_report.py
├── tests/
│   └── test_disk_report.py
└── README.md
```

---

## 🔧 Requirements

* Python 3.10+
* pytest (for testing)

Install dependencies:

```bash
pip install pytest
```

---

## 🧭 Future improvements

* Support for multiple paths in one run
* JSON output (for monitoring systems)
* Integration with system monitoring tools
* Scheduled execution (cron / systemd timer)

---

## 📄 License

MIT License

