#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Setup script for DevCheck Pro
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README
readme_path = Path(__file__).parent / "README.md"
long_description = readme_path.read_text(encoding="utf-8") if readme_path.exists() else ""

setup(
    name="devcheck-pro",
    version="1.0.0",
    author="AI Developer",
    author_email="",
    description="AI Coding Agent Environment Diagnostic & Optimization Engine",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/DevCheck-Pro",
    py_modules=["devcheck_pro"],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Debuggers",
        "Topic :: System :: Systems Administration",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "devcheck-pro=devcheck_pro:main",
            "devcheck=devcheck_pro:main",
        ],
    },
    keywords="ai coding agent diagnostic environment cli tool",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/DevCheck-Pro/issues",
        "Source": "https://github.com/yourusername/DevCheck-Pro",
    },
)
