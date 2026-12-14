# perception: see, locate and plan on the YAM arms

Ambarish's part of the team's robohack hackathon work (two YAM arms, one top D435 and two
wrist D405 depth cameras), moved here so it runs on its own.

- **3D objects from 3 cameras** (`yam_perception/pose`): fuses the cameras into one point
  cloud in the arm's base frame, cuts out the arms with forward kinematics, finds the table
  and splits objects. Named by Grounding DINO + SAM 2 masks; positions come from depth.
- **6D pose** (`yam_perception/cloud/pose6d.py`, `foundationpose_service.py`): NVIDIA
  FoundationPose refines each box-shaped object's full rotation.
- **Stream monitor and data collector** (`cloud/vlm.py`, `cloud/collector.py`,
  `cloud/cosmos_service.py`): a vision-language model describes the stream; scene changes
  (objects moved 30 mm or more, appeared or gone, arm moves) save 3D samples.
- **Pick-and-place planning** (`yam_perception/plan`): IK and collision-checked paths within
  the station's safety limits. Plans only: nothing is sent to the robot.
- **Demo page** (`cloud/server.py`, `cloud/demo.html`): live or replay cameras, model choice,
  3D view, planning panel.

Details, measurements and limits: [yam_perception/pose/README.md](yam_perception/pose/README.md).

## Run

```bash
cd perception
uv sync --extra cloud --extra pose
uv run --extra cloud --extra pose pytest -q tests
uv run --extra cloud uvicorn yam_perception.cloud.server:app --port 8700   # demo, synthetic replay scene
```

GPU models: `uv sync --extra cloud-gpu`; FoundationPose: `yam_perception/cloud/setup_foundationpose.sh`.

## Credits

The station model, safety limits, poses, overhead camera calibration and forward kinematics
(`yam_perception/assets/station/` except `wrist_cameras.json` and `live_joints.json`, and
`yam_perception/kin/`) are from teammate delvingdeep's work in robohack, included with their OK.
