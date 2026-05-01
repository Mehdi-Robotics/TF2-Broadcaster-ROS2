from setuptools import find_packages, setup

package_name = 'tf2_broadcaster_ros2'

setup(
    name=package_name,
    version='0.0.1',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Mehdi-Robotics',
    maintainer_email='mehdi-robotics@users.noreply.github.com',
    description='TF2 Broadcaster statique et dynamique avec listener',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'static_tf_broadcaster = tf2_broadcaster_ros2.static_tf_broadcaster:main',
            'dynamic_tf_broadcaster = tf2_broadcaster_ros2.dynamic_tf_broadcaster:main',
            'tf2_listener = tf2_broadcaster_ros2.tf2_listener:main',
        ],
    },
)
