# Shared 3D project handoff

Example architecture: a user-controlled local Blender MCP host connects to supported model clients. Connections and actual capabilities must be verified in each session; a configuration file alone is not proof.

1. Start on a disposable scene or approved copy; confirm exact file, original goal and scope. Back up settings before authorized changes. Keep local server disabled when not needed and do not expose it publicly.
2. Inspect available tools and permissions, not just installed integrations. Test a read-only summary first. Restrict exposed operations to what is necessary; ask for required permissions per operation. If an interface hides the code or complete effects, note that limitation.
3. Divide work into small ordered tasks with one writer to the shared file. For example, agent A creates a floor, agent B adds a sphere, agent C adds a bevel to a cube, agent D adds a cylinder. Each stage has a scene inventory/check and saving before the next model writes.
4. Verify final geometry, scene bounds, material/camera state relevant to task, save, then reopen/check as appropriate. Record each model's actual result separately from untested client paths. Stop on conflicts and restore the approved copy if needed.
5. No automatic permission, unattended code execution, public endpoint, or installation is granted by this guide.

This is a generalized example of a previously observed sequential workflow; ordinary chat and desktop integrations can differ. It is not a live connectivity claim.
