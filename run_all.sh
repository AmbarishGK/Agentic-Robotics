#!/bin/sh
# One command: train the toy source policy, run the tests, run one edit run, check the requirements.
# Use it after: pip install -r requirements.txt
set -e
export CUDA_VISIBLE_DEVICES=""
python -m wsp_lab.train_source
python -m pytest -q tests
python -m wcp.run --config configs/toy_arm.json --out outputs/toy_arm_run
python -m wcp.replay outputs/toy_arm_run
python scripts/check_requirements.py
