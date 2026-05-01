# TF2 Broadcaster ROS2

Publication de transforms statiques et dynamiques entre frames avec TF2, et lecture de ces transforms avec un listener.

## Prérequis

- ROS2 Jazzy

## Structure

```
src/
└── tf2_broadcaster_ros2/
    └── tf2_broadcaster_ros2/
        ├── static_tf_broadcaster.py    # Transforms fixes (base_link→laser, base_link→imu)
        ├── dynamic_tf_broadcaster.py   # Transform animée (base_link→camera en orbite)
        └── tf2_listener.py             # Lecture et affichage des transforms
```

**Frames publiées :**

| Parent | Enfant | Type | Description |
|---|---|---|---|
| `base_link` | `laser_frame` | Statique | LiDAR à l'avant (x=0.2, z=0.1) |
| `base_link` | `imu_frame` | Statique | IMU au centre (z=0.05) |
| `base_link` | `camera_frame` | Dynamique | Caméra en orbite circulaire |

## Build

```bash
source /opt/ros/jazzy/setup.bash
git clone https://github.com/Mehdi-Robotics/TF2-Broadcaster-ROS2.git
cd TF2-Broadcaster-ROS2

colcon build
source install/setup.bash
```

## Lancement

**Terminal 1 — broadcaster statique :**
```bash
source install/setup.bash
ros2 run tf2_broadcaster_ros2 static_tf_broadcaster
```

**Terminal 2 — broadcaster dynamique :**
```bash
source install/setup.bash
ros2 run tf2_broadcaster_ros2 dynamic_tf_broadcaster
```

**Terminal 3 — listener :**
```bash
source install/setup.bash
ros2 run tf2_broadcaster_ros2 tf2_listener
```

Vérification directe :
```bash
ros2 run tf2_ros tf2_echo base_link laser_frame
ros2 run tf2_tools view_frames
```

## Comportement attendu

```
[tf2_listener] base_link -> laser_frame  | pos=(0.200, 0.000, 0.100) | quat=(0.000, 0.000, 0.000, 1.000)
[tf2_listener] base_link -> imu_frame    | pos=(0.000, 0.000, 0.050) | quat=(0.000, 0.000, 0.000, 1.000)
[tf2_listener] base_link -> camera_frame | pos=(0.298, 0.019, 0.200) | quat=(0.000, 0.000, 0.031, 0.999)
```
