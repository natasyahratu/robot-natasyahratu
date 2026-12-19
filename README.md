# robot-natasyahratu

[![CI](https://github.com/natasyahratu/robot-natasyahratu/actions/workflows/ci.yml/badge.svg)](https://github.com/natasyahratu/robot-natasyahratu/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/natasyahratu/robot-natasyahratu?include_prereleases)](https://github.com/natasyahratu/robot-natasyahratu/releases)

Repositori latihan Version Control dan CI/CD untuk Robotika. Isinya program PID sederhana (Python) untuk kontrol kecepatan motor, lengkap dengan unit test dan workflow GitHub Actions yang menjalankan test otomatis.

## Struktur Folder

```
robot-natasyahratu/
├── hardware/        # skematik, BOM, tautan CAD
├── firmware/        # low level: STM32/ESP32
├── ros2_ws/src/
│   ├── robot_description/   # URDF/Xacro, mesh
│   ├── robot_control/       # kontroler PID (pid.py) dan unit test
│   ├── robot_navigation/    # navigasi, SLAM
│   └── robot_perception/    # deteksi objek, AI
├── docker/          # lingkungan build
├── docs/adr/        # catatan keputusan arsitektur
└── .github/workflows/       # definisi pipeline CI
```

## Menjalankan Unit Test

```bash
python3 -m pytest ros2_ws/src/robot_control -v
```

## Konvensi Commit

Pesan commit memakai Conventional Commits: `tipe(lingkup): deskripsi`, misalnya `feat(ctrl): tambah kontroler PID dasar`.

## Riwayat Versi

| Versi | Isi |
|-------|-----|
| v0.1.0 | PID dasar, anti-windup, unit test, CI |

Detail lengkap ada di halaman [Releases](https://github.com/natasyahratu/robot-natasyahratu/releases).
