import os
from glob import glob
from setuptools import setup

package_name = 'diff_to_ackermann'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'test'), glob('test/*.py')),
        (os.path.join('share', package_name, 'systemd'), glob('systemd/*.service')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Salvatore Piccolo',
    maintainer_email='sal.piccolo27@gmail.com',
    description='Package containing a node that converts velocity commands for a differential '
    'drive robot to velocity commands for an Ackermann drive robot.',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'conversion_node = diff_to_ackermann.conversion_node:main'
        ],
    },
)
