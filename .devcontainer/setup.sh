#!/usr/bin/env bash
# Installs arduino-cli, the ESP32 core and the libraries, so the AI can build firmware.
set -e
ARDUINO_CLI_VERSION=1.3.1
if ! command -v arduino-cli >/dev/null; then
  curl -fsSL https://raw.githubusercontent.com/arduino/arduino-cli/master/install.sh \
    | sudo BINDIR=/usr/local/bin sh -s "$ARDUINO_CLI_VERSION"
fi
python3 tools/bb.py setup
