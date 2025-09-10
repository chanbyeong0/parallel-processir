#!/usr/bin/env python
# -*- coding: utf-8 -*-

from setuptools import setup, find_packages

# Read README file
with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

# Read requirements
with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="audion-parallel-processor",
    version="1.0.0",
    author="MAGO",
    author_email="contact@mago.ai",
    description="Audion API용 고성능 병렬 처리 라이브러리",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/mago/audion-parallel-processor",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Internet :: WWW/HTTP :: HTTP Servers",
        "Topic :: Multimedia :: Sound/Audio :: Analysis",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-asyncio>=0.21.0",
            "black>=22.0.0",
            "flake8>=4.0.0",
            "mypy>=1.0.0",
        ],
        "monitoring": [
            "loguru>=0.6.0",
            "tqdm>=4.64.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "audion-parallel=audion_parallel.cli:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
    keywords="audion, audio, parallel, processing, batch, async",
    project_urls={
        "Bug Reports": "https://github.com/mago/audion-parallel-processor/issues",
        "Source": "https://github.com/mago/audion-parallel-processor",
        "Documentation": "https://audion-parallel-processor.readthedocs.io/",
    },
)
