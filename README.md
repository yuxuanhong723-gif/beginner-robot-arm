# Beginner Robot Arm – SolidWorks Practice Drawing Package

A small teaching project for learning SolidWorks basics by modeling a simple robot arm. It contains a Python script that generates a multi-page 2D drawing package (assembly drawing plus part drawings with dimensions and modeling notes), and the generated PDF.

The drawings are aimed at practising core SolidWorks features: sketches, extrude, revolve, patterns and assembly mates (units: mm; teaching version v1.0).

## Contents

```text
├─ scripts/
│  └─ make_drawing_package.py      # generates the drawing package with ReportLab
└─ outputs/
   └─ beginner_robot_arm_drawing_package_2026-07-28.pdf   # generated 5-page drawing package
```

## How to regenerate the PDF

```bash
pip install reportlab
python scripts/make_drawing_package.py
```

Note: the script writes to a hard-coded Windows output path (`OUT` near the top of the file) and tries to register the Microsoft YaHei font (`C:\Windows\Fonts\msyh.ttc`) for Chinese labels, falling back to Helvetica. Edit `OUT` before running on another machine.

## Tools & technologies

Python, ReportLab (PDF drawing), SolidWorks (target modeling tool).
