# SO-101 Robotic Arm – ROS 2 Motion Planning & Simulation

## Project Overview

This repository contains the work carried out during my robotics internship at **Larsen & Toubro – Engineering Design and Research Centre (EDRC)**.

The project focuses on developing a simulation and motion-planning framework for the SO-101 robotic manipulator using ROS 2 and modern robotics tools.

The primary objective was to integrate robot description, motion planning, and physics-based simulation to evaluate robotic arm movements and validate pick-and-place operations.

## Technical Workflow

The project follows an integrated robotics workflow:

1. **Robot Description:** Developed and configured the SO-101 robot description using URDF.
2. **ROS 2 Integration:** Integrated the robotic manipulator into ROS 2 Humble.
3. **Motion Planning:** Used MoveIt 2 for trajectory generation, motion planning, and manipulation tasks.
4. **Python Integration:** Developed a custom Python bridge to facilitate communication between the robotics framework and the simulation environment.
5. **Physics Simulation:** Integrated the robot with MuJoCo for physics-based simulation.
6. **Task Validation:** Evaluated robot motion and performed simulated pick-and-place operations.

## Technologies & Tools

| Category | Technologies |
|---|---|
| Robotics Middleware | ROS 2 Humble |
| Motion Planning | MoveIt 2 |
| Robot Description | URDF |
| Programming | Python |
| Physics Simulation | MuJoCo |
| Visualization | RViz |
| Operating System | Ubuntu |

## System Architecture

```text
       SO-101 Robot Model
              |
             URDF
              |
          ROS 2 Humble
              |
           MoveIt 2
              |
       Motion Planning
              |
       Python Bridge
              |
           MuJoCo
              |
     Physics Simulation
              |
    Pick-and-Place Testing
```

## Key Learning Outcomes

- Robot modelling and URDF configuration.
- ROS 2 architecture and package integration.
- Manipulator kinematics and motion planning.
- MoveIt 2 configuration and trajectory generation.
- Communication between robotics software and physics simulators.
- Simulation-based validation of robotic manipulation tasks.

## Repository Structure

```text
SO-101-Robotics/
│
├── README.md
│
├── robot_description/
│   └── URDF and robot model files
│
├── ros2_ws/
│   └── ROS 2 packages
│
├── moveit_config/
│   └── MoveIt 2 configuration
│
├── mujoco/
│   └── MuJoCo simulation files
│
├── scripts/
│   └── Python integration scripts
│
└── media/
    └── Simulation screenshots and videos
```

*Note: The directory structure above is illustrative. Adapt it to the actual files included in this repository.*

## Acknowledgements

This project was undertaken as part of my robotics internship at **Larsen & Toubro (L&T), Engineering Design and Research Centre (EDRC), Heavy Civil Infrastructure**.

I would like to thank my mentors and the EDRC team for their guidance and support throughout the internship.

---

**Focus Areas:** Robotics | ROS 2 | Motion Planning | Robot Manipulation | MuJoCo Simulation
