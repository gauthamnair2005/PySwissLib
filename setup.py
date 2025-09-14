from setuptools import setup, find_packages
import re

# Read the version from the main library file
# This is a good practice to avoid duplication
def get_version():
    with open('pyswisslib.py', 'r') as f:
        version_match = re.search(r'Version: (\d+\.\d+\.\d+)', f.read())
        if version_match:
            return version_match.group(1)
    raise RuntimeError("Unable to find version string.")

# Read the contents of the README file for the long_description
with open('README.md', 'r', encoding='utf-8') as f:
    long_description = f.read()

setup(
    name='pyswisslib',
    version=get_version(),
    author='Gautham Nair',
    author_email='gautham.nair.2005@gmail.com',
    description='A comprehensive utility library for Python',
    long_description=long_description,
    long_description_content_type='text/markdown',
    url='https://github.com/gauthamnair2005/pyswisslib',
    py_modules=['pyswisslib'],
    license='GPLv3',
    install_requires=[
        'numpy',
        'pandas',
        'matplotlib',
        'seaborn',
        'torch',
        'scikit-learn',
        'requests'
    ],
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: GNU General Public License v3 or later (GPLv3+)',
        'Operating System :: OS Independent',
        'Development Status :: Stable',
        'Intended Audience :: Developers',
        'Intended Audience :: Science/Research',
        'Topic :: Software Development :: Libraries :: Python Modules',
        'Topic :: Utilities',
    ],
    python_requires='>=3.6',
)
