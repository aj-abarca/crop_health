import subprocess
import sys
import requests
import tempfile
import re
import json


def classify(image):
    cmd = [
        "imagenet",
        f"--model=resnet18.onnx",
        f"--labels=labels.txt",
        "--input-blob=input_0",
        "--output-blob=output_0",
        image,
        "/tmp/out.jpg"
    ]

    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True
    )

    output = result.stdout + result.stderr

    match = re.search(
        r"imagenet:\s+([\d.]+)% class #\d+ \((.*?)\)",
        output
    )

    if not match:
        raise RuntimeError(output)

    confidence = float(match.group(1))
    label = match.group(2)

    return label, confidence


def ask_llm(label, confidence):
    payload = {
        "model": "phi3",
        "prompt": f"""
A crop image classifier detected:

Disease: {label}
Confidence: {confidence:.1f}%

Explain:
1. What this means
2. Severity
3. What farmer should do

Keep it short and practical.
""",
        "stream": False
    }

    cmd = [
        "curl",
        "-s",
        "http://localhost:11434/api/generate",
        "-d",
        json.dumps(payload)
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)

    try:
        data = json.loads(result.stdout)
        return data.get("response", result.stdout)
    except:
        return result.stdout


if len(sys.argv) != 2:
    print("Usage:")
    print("python3 crop_health.py image.jpg")
    print("or")
    print("python3 crop_health.py https://...")
    sys.exit(1)

arg = sys.argv[1]

if arg.startswith("http"):
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".jpg")
    tmp.write(requests.get(arg).content)
    tmp.close()
    image = tmp.name
else:
    image = arg

label, conf = classify(image)

print(f"\nPrediction : {label}")
print(f"Confidence : {conf:.1f}%")

print("\nAI Analysis\n")
print(ask_llm(label, conf))