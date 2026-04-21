from setuptools import setup, find_packages

setup(
    name="flexui",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "flask",
        "click"
    ],
    entry_points={
        'console_scripts': [
            'flexui=flexui.library.cli.cli:cli',
        ],
    },
)
