#!/bin/bash

set -e

echo "Starting Jetson Inference container..."

docker run --rm -it \
  --runtime nvidia \
  --network=host \
  -v "$PWD:/crop_project" \
  -w /crop_project \
  dustynv/jetson-inference:r36.3.0 \
  bash
