"""Setup for gradefetcher XBlock."""
import os

from pathlib import Path
from setuptools import setup

this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text()


def package_data(pkg, roots):
    """Generic function to find package_data.

    All of the files under each of the `roots` will be declared as package
    data for package `pkg`.

    """
    data = []
    for root in roots:
        for dirname, _, files in os.walk(os.path.join(pkg, root)):
            for fname in files:
                data.append(os.path.relpath(os.path.join(dirname, fname), pkg))

    return {pkg: data}


setup(
    name='xblock-grade-fetcher',
    version='0.6.0',
    description='Grade Fetcher',
    long_description=long_description,
    long_description_content_type='text/markdown',
    url='https://github.com/dhis2-sre/xblock-grade-fetcher',
    license='MIT',
    author='appsembler',
    keywords='python edx gradefetcher xblock',
    packages=[
        'gradefetcher',
    ],
    install_requires=[
        'XBlock',
    ],
    classifiers=[
        'Development Status :: 4 - Beta',
        'Framework :: Django',
        'Framework :: Django :: 4.2',
        'Framework :: Django :: 5.2',
        'Intended Audience :: Developers',
        'Natural Language :: English',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
    ],
    entry_points={
        'xblock.v1': [
            'gradefetcher = gradefetcher:GradeFetcherXBlock',
        ]
    },
    package_data=package_data("gradefetcher", ["static", "public", "translations"]),
)
