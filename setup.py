"""Setup script for poisson-products."""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="poisson-products",
    version="0.1.0",
    description="Poisson Distribution for Data-Driven Product Optimization",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/selvaggiesteban/poisson_for_products",
    author="Esteban Selvaggi",
    author_email="selvaggiesteban@gmail.com",
    license="MIT",
    packages=find_packages(),
    py_modules=["main"],
    entry_points={
        "console_scripts": [
            "poisson-products=main:main",
        ],
    },
    python_requires=">=3.10",
    install_requires=[],
    extras_require={
        "dev": ["pytest", "pytest-cov"],
        "viz": ["matplotlib"],
        "ai": ["anthropic"],
        "full": ["matplotlib", "anthropic", "playwright"],
    },
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Programming Language :: Python :: 3.14",
        "Topic :: Software Development :: Quality Assurance",
        "Topic :: Software Development :: Testing",
    ],
)
