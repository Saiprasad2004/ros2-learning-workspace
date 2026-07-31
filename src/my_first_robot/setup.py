from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'my_first_robot'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'),
         glob('launch/*.launch.py')
        ),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='prasad',
    maintainer_email='prasad@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
    'console_scripts': [
        'hello_node = my_first_robot.hello_node:main',
        'timer_node = my_first_robot.timer_node:main',
        'publisher_node = my_first_robot.publisher_node:main',
        'subscriber_node = my_first_robot.subscriber_node:main',
        'add_two_ints_server = my_first_robot.add_two_ints_server:main',
        'add_two_ints_client = my_first_robot.add_two_ints_client:main',

    ],

},
)
