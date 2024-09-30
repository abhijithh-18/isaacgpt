import carb
from omni.isaac.core.prims.xform_prim import XFormPrim
from omni.isaac.dofbot.controllers import PickPlaceController
from omni.isaac.dofbot.tasks import PickPlace
from omni.isaac.examples.base_sample import BaseSample

class RoboParty(BaseSample):
    def __init__(self) -> None:
        super().__init__()
        self._task = None
        self._controller = None
        self._articulation_controller = None
        self._pick_place_task_params = None
        self._robot = None

    def setup_scene(self):
        world = self.get_world()
        self._task = PickPlace(name="task_2", offset=[0, -1, 0])
        world.add_task(self._task)

    async def setup_post_load(self):
        self._task = self._world.get_task(name="task_2")
        self._robot = self._world.scene.get_object(self._task.get_params()["robot_name"]["value"])
        self._pick_place_task_params = self._task.get_params()

        self._controller = PickPlaceController(
            name="pick_place_controller",
            gripper=self._robot.gripper,
            robot_articulation=self._robot
        )

        self._articulation_controller = self._robot.get_articulation_controller()

    def _on_start_party_physics_step(self, step_size):
        observations = self._world.get_observations()

        actions = self._controller.forward(
            picking_position=observations[self._pick_place_task_params["cube_name"]["value"]]["position"],
            placing_position=observations[self._pick_place_task_params["cube_name"]["value"]]["target_position"],
            current_joint_positions=observations[self._pick_place_task_params["robot_name"]["value"]]["joint_positions"],
            end_effector_offset=[0, -0.06, 0]
        )
        self._articulation_controller.apply_action(actions)

    async def _on_start_party_event_async(self):
        world = self.get_world()
        world.add_physics_callback("sim_step", self._on_start_party_physics_step)
        await world.play_async()

    async def setup_pre_reset(self):
        world = self.get_world()
        if world.physics_callback_exists("sim_step"):
            world.remove_physics_callback("sim_step")
        if self._controller:
            self._controller.reset()

    def world_cleanup(self):
        self._task = None
        self._controller = None
        self._articulation_controller = None
        self._pick_place_task_params = None
        self._robot = None
