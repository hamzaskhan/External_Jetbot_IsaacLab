# Copyright (c) 2022-2025, The Isaac Lab Project Developers (https://github.com/isaac-sim/IsaacLab/blob/main/CONTRIBUTORS.md).
# All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

# from isaaclab_assets.robots.cartpole import CARTPOLE_CFG
from AngularARCticulation.robots.jetbot import JETBOT_CONFIG
from AngularARCticulation.robots.single_actuator import SINGLE_ACTUATOR_CONFIG

from isaaclab.assets import ArticulationCfg
from isaaclab.envs import DirectRLEnvCfg
from isaaclab.scene import InteractiveSceneCfg
from isaaclab.sim import SimulationCfg
from isaaclab.utils import configclass


# @configclass
# class AngulararcticulationEnvCfg(DirectRLEnvCfg):
#     # env
#     decimation = 2
#     episode_length_s = 5.0
#     # - spaces definition
#     action_space = 1
#     observation_space = 4
#     state_space = 0

#     # simulation
#     sim: SimulationCfg = SimulationCfg(dt=1 / 120, render_interval=decimation)

#     # robot(s)
#     robot_cfg: ArticulationCfg = CARTPOLE_CFG.replace(prim_path="/World/envs/env_.*/Robot")

#     # scene
#     scene: InteractiveSceneCfg = InteractiveSceneCfg(num_envs=4096, env_spacing=4.0, replicate_physics=True)

#     # custom parameters/scales
#     # - controllable joint
#     cart_dof_name = "slider_to_cart"
#     pole_dof_name = "cart_to_pole"
#     # - action scale
#     action_scale = 100.0  # [N]
#     # - reward scales
#     rew_scale_alive = 1.0
#     rew_scale_terminated = -2.0
#     rew_scale_pole_pos = -1.0
#     rew_scale_cart_vel = -0.01
#     rew_scale_pole_vel = -0.005
#     # - reset states/conditions
#     initial_pole_angle_range = [-0.25, 0.25]  # pole angle sample range on reset [rad]
#     max_cart_pos = 3.0  # reset if cart exceeds this position [m]

@configclass
class AngulararcticulationEnvCfg(DirectRLEnvCfg):
    # env
    decimation = 2
    episode_length_s = 10.0  # Longer episodes for rotation task
    # - spaces definition
    action_space = 1  # Single scalar: angular velocity command
    observation_space = 2  # [cos(theta), sin(theta)] for angle encoding
    state_space = 0
    # simulation
    sim: SimulationCfg = SimulationCfg(dt=1 / 120, render_interval=decimation)
    # robot(s) - single actuator/wheel
    robot_cfg: ArticulationCfg = SINGLE_ACTUATOR_CONFIG.replace(prim_path="/World/envs/env_.*/root")
    # scene
    scene: InteractiveSceneCfg = InteractiveSceneCfg(num_envs=100, env_spacing=2.0, replicate_physics=True)
    
    # Joint name - matches the RevoluteJoint in your USDC file
    dof_names = ["RevoluteJoint"]
     
    # Reward parameters
    target_angular_velocity = 3.0  # Target velocity in rad/s (clockwise)
    action_scale = 5.0  # Scale for velocity command