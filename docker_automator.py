import subprocess
import json
from pathlib import Path

dockerfiles = Path("dockerfiles")

images = {
    "ubuntu": dockerfiles / "ubuntu.dockerfile",
    "alpine": dockerfiles / "alpine.dockerfile",
    "fedora": dockerfiles / "fedora.dockerfile",
    "arch"  : dockerfiles / "arch.dockerfile",
    "debain": dockerfiles / "debian.dockerfile"
}

results = {}

def run_test(name, dockerfile):
    tag = f"randtest-{name}"
    print(f"\n🛠️ Building image: {name}")
    subprocess.run(["docker", "build", "-t", tag, "-f", dockerfile, "."], check=True)

    print(f"🚀 Running container: {name}")
    result = subprocess.run(["docker", "run", "--rm", tag], capture_output=True, text=True)
    print(f"📦 Output from {name}:\n{result.stdout}")
    results[name] = result.stdout

    print(f"Deleting image: {tag}")
    subprocess.run(["docker", "rmi", tag])

if __name__ == "__main__":
    for name, path in images.items():
        run_test(name, path)

    with open("results.txt", "w") as f:
        for name, result in results.items():
            f.write(f"{name}: {result}")
