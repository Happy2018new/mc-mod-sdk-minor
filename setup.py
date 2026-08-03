from setuptools import find_packages, setup


setup(
    name="mc-netease-sdk",
    version="3.9.0.79920",
    description="Minecraft Netease Edition modAPI",
    author="mc_netease_sdk",
    author_email="mc_sdk@163.com",
    url="http://mc.163.com/dev/mcmanual/mc-dev/mcdocs",
    license="MIT Licence",
    platforms=["any"],
    classifiers=[
        "Programming Language :: Python :: 2",
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],
    packages=find_packages(exclude=("tests", "tests.*")),
    py_modules=["mod_log"],
)
