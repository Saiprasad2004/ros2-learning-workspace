import os
from setuptools import find_packages, setup

package_name = 'my_robot_description'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), ['launch/display.launch.py','launch/gazebo.launch.py',]),
        (os.path.join('share', package_name, 'urdf'), ['urdf/my_robot.urdf']),
        (os.path.join('share', package_name, 'worlds'), ['worlds/empty.world',]),
        (os.path.join('share', package_name, 'rviz'),['rviz/my_robot.rviz']),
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
        ],
    },
)
