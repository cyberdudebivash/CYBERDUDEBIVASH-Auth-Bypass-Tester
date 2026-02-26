from setuptools import setup, find_packages

setup(
    name='cyberdudebivash-auth-bypass-tester',
    version='1.0.0-gumroad',
    packages=find_packages(),
    install_requires=[
        'aiohttp==3.9.3',
        'pyyaml==6.0.1',
    ],
    entry_points={
        'console_scripts': [
            'cdb-auth-tester = auth_bypass_tester:main',
        ],
    },
    author='CyberDudeBivash',
    description='Premium Authentication Bypass Tester for Threat Intel - Gumroad Edition',
    license='MIT',
    keywords='cybersecurity auth-bypass tester premium',
    url='https://gumroad.com/cyberdudebivash',  # Update to your Gumroad link
)