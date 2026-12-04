#!/usr/bin/env python3
"""bb: the BotBench helper. The AI runs these commands; students don't need to.

  bb setup              install the ESP32 core and libraries (pinned versions)
  bb new <name>         start a new project in projects/<name>/
  bb build <name>       compile a project and report errors in plain words
  bb list               list the projects
  bb publish "<what>"   save and send the work to GitHub; the firmware page updates in about 2 minutes
"""
import os, re, subprocess, sys, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECTS = ROOT / "projects"
BUILD = ROOT / "build"

# One place for every version. Change these only after testing on a real board.
FQBN = "esp32:esp32:esp32s3:CDCOnBoot=cdc,FlashSize=8M,PSRAM=enabled,PartitionScheme=default_8MB"
CORE = "esp32:esp32@3.3.0"
CORE_URL = "https://espressif.github.io/arduino-esp32/package_esp32_index.json"
LIBRARIES = [
    "Adafruit NeoPixel@1.12.3",
    "U8g2@2.35.30",
    "ESP32Servo@3.0.6",
    "AccelStepper@1.64",
    "MFRC522@1.4.11",
    "HX711 Arduino Library@0.7.5",
    "Adafruit MPU6050@2.2.6",
    "VL53L0X@1.3.1",
]
NAME_RE = re.compile(r"^[a-z][a-z0-9-]{0,39}$")


def run(cmd, **kw):
    print("$ " + " ".join(cmd), flush=True)
    return subprocess.run(cmd, **kw)


def cli():
    exe = shutil.which("arduino-cli")
    if not exe:
        sys.exit("arduino-cli is not installed. Run: bash .devcontainer/setup.sh")
    return exe


def setup():
    ac = cli()
    run([ac, "config", "init", "--overwrite"], check=True)
    run([ac, "config", "add", "board_manager.additional_urls", CORE_URL], check=True)
    run([ac, "core", "update-index"], check=True)
    run([ac, "core", "install", CORE], check=True)
    run([ac, "lib", "install", *LIBRARIES], check=True)
    print("\nSetup finished: the ESP32 tools and libraries are installed.")


def new(name):
    if not NAME_RE.match(name):
        sys.exit("Project names use lowercase letters, numbers and dashes, and start with a letter, e.g. 'servo-dance'.")
    folder = PROJECTS / name
    if folder.exists():
        sys.exit(f"projects/{name} already exists. Pick another name.")
    folder.mkdir(parents=True)
    (folder / f"{name}.ino").write_text(
        f"// {name}: (describe what this project does in one sentence)\n\n"
        "#include <BotBench.h>\n\n"
        "void setup() {\n  Serial.begin(115200);\n  Serial.println(\"" + name + " started\");\n}\n\n"
        "void loop() {\n}\n"
    )
    print(f"Created projects/{name}/{name}.ino")


def build(name):
    folder = PROJECTS / name
    if not (folder / f"{name}.ino").exists():
        sys.exit(f"There is no project called '{name}'. Projects: {', '.join(projects()) or 'none'}")
    out = BUILD / name
    out.mkdir(parents=True, exist_ok=True)
    r = run([cli(), "compile", "--fqbn", FQBN, "--library", str(ROOT / "lib" / "BotBench"),
             "--export-binaries", "--output-dir", str(out), str(folder)])
    if r.returncode != 0:
        sys.exit(f"\nBUILD FAILED for '{name}'. Read the first 'error:' line above and fix it.")
    merged = sorted(out.glob("*.merged.bin"))
    if not merged:
        sys.exit("Build worked but no merged .bin was made. Check the ESP32 core version.")
    print(f"\nBUILD OK: {name} compiles. Firmware: {merged[0].relative_to(ROOT)}")


def projects():
    return sorted(p.name for p in PROJECTS.iterdir() if p.is_dir() and (p / f"{p.name}.ino").exists())


def publish(message):
    os.chdir(ROOT)
    run(["git", "add", "-A"], check=True)
    if run(["git", "diff", "--cached", "--quiet"]).returncode == 0:
        print("Nothing new to publish.")
    else:
        run(["git", "commit", "-q", "-m", message], check=True)
    run(["git", "pull", "--rebase", "-q"], check=True)
    run(["git", "push", "-q"], check=True)
    print("\nPUBLISHED. GitHub is now building the firmware (about 2 minutes).")
    print("Then open your firmware page and pick it from the list.")


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help", "help"):
        print(__doc__); return
    cmd, args = argv[1], argv[2:]
    if cmd == "setup": setup()
    elif cmd == "new" and len(args) == 1: new(args[0])
    elif cmd == "build" and len(args) == 1: build(args[0])
    elif cmd == "list": print("\n".join(projects()))
    elif cmd == "publish" and len(args) >= 1: publish(" ".join(args))
    else: print(__doc__); sys.exit(1)


if __name__ == "__main__":
    main(sys.argv)
