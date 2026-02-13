# Copyright (c) 2022-2025, The Isaac Lab Project Developers (https://github.com/isaac-sim/IsaacLab/blob/main/CONTRIBUTORS.md).
# All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

import isaaclab.sim as sim_utils
from isaaclab.assets import ArticulationCfg
from isaaclab.actuators import ImplicitActuatorCfg


SINGLE_ACTUATOR_CONFIG = ArticulationCfg(
    spawn=sim_utils.UsdFileCfg(
        usd_path="/home/uzair/Downloads/Actuator_1.usdc",
        # Optionally set articulation properties
        articulation_props=sim_utils.ArticulationRootPropertiesCfg(
            enabled_self_collisions=False,
        ),
    ),
    actuators={
        "wheel_actuator": ImplicitActuatorCfg(
            # This will match any joint in the asset - adjust if you know the exact joint name
            joint_names_expr=[".*"],
            damping=0.1,  # Small damping for smooth rotation
            stiffness=None,  # None for velocity control (not position control)
        )
    },
)
