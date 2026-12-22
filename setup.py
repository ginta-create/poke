from setuptools import find_packages, setup

package_name = 'pokeapi_ros'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools', 'requests'],
    zip_safe=True,
    maintainer='Ginta',
    maintainer_email='gintauchi@gmail.com',
    description='Publish Pokemon data from PokéAPI to a ROS 2 topic.',
    license='BSD-3-Clause',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'pokemon_publisher = pokeapi_ros.pokemon_publisher:main',
        ],
    },
)
