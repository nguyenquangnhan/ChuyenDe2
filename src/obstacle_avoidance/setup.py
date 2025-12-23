from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'obstacle_avoidance'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        
        # --- ĐÂY LÀ DÒNG BẠN ĐANG THIẾU ---
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
        # ----------------------------------
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='nhan',
    maintainer_email='nhan@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'avoidance_node = obstacle_avoidance.avoidance_node:main',
        ],
    },
)
