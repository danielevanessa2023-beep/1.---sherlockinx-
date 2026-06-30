from setuptools import setup, find_packages

setup(
    name="shelllock",
    version="1.0.0",
    description="ShelLock OSINT — Social Media Intelligence Engine",
    author="Shellock / obunny",
    python_requires=">=3.8",
    install_requires=[
        "requests>=2.31.0",
        "beautifulsoup4>=4.12.0",
        "rich>=13.7.0",
        "colorama>=0.4.6",
    ],
    py_modules=["shelllock"],
    entry_points={
        "console_scripts": [
            "sherlock=shelllock:main",
        ],
    },
)
