# Copyright (c) 2022-2024, The Isaac Lab Project Developers.
# All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

"""This script demonstrates how to create a simple stage in Isaac Sim.

.. code-block:: bash

    # Usage
    ./isaaclab.sh -p source/standalone/tutorials/00_sim/create_empty.py

"""

"""Launch Isaac Sim Simulator first."""


import argparse

from omni.isaac.lab.app import AppLauncher

# create argparser
parser = argparse.ArgumentParser(description="Tutorial on creating an empty stage.")
# append AppLauncher cli args
AppLauncher.add_app_launcher_args(parser)
# parse the arguments
args_cli = parser.parse_args()
# launch omniverse app
app_launcher = AppLauncher(args_cli)
simulation_app = app_launcher.app

"""Rest everything follows."""

from omni.isaac.lab.sim import SimulationCfg, SimulationContext
import omni.isaac.core.utils.extensions as extensions_util

extensions_util.enable_extension("omni.isaac.dofbot")

from omni.isaac.core import World
from omni.isaac.dofbot.controllers import PickPlaceController
from omni.isaac.dofbot.tasks import PickPlace

import numpy as np


def main():
    """Main function."""

    world = World()
    task = PickPlace(name="task", offset=np.array([0, -1, 0]))
    world.add_task(task)
    world.reset()
    pick_place_task_params = task.get_params()
    dofbot = world.scene.get_object(pick_place_task_params["robot_name"]["value"])
    controller = PickPlaceController(name="pick_place_controller", gripper=dofbot.gripper, robot_articulation=dofbot)
    articulation_controller = dofbot.get_articulation_controller()


    
    print("[INFO]: Setup complete...")

    # Simulate physics
    while simulation_app.is_running():
        # perform step
        observations = world.get_observations()
        actions = controller.forward(
            picking_position=observations[pick_place_task_params["cube_name"]["value"]]["position"],
            placing_position=observations[pick_place_task_params["cube_name"]["value"]]["target_position"],
            current_joint_positions=observations[pick_place_task_params["robot_name"]["value"]][
                "joint_positions"
            ],
            end_effector_offset=np.array([0, -0.06, 0]),
)

        print(f"Obs : {observations} \n Actions: {actions}")

        articulation_controller.apply_action(actions)

        world.step()

if __name__ == "__main__":
    # run the main function
    main()
    # close sim app
    simulation_app.close()