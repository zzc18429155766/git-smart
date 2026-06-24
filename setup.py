from setuptools import setup, find_packages

setup(
    name='git-smart',
    version='1.0.0',
    description='Smart git commands that save you time',
    author='Alan Zhang',
    author_email='zzc18429155766@gmail.com',
    url='https://github.com/zzc18429155766/git-smart',
    py_modules=['git_smart'],
    entry_points={
        'console_scripts': [
            'git-smart=git_smart:main',
        ],
    },
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
    ],
)
