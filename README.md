# Crop Health Aid

This model detects the type of plant and also any possible infections or diseases. It will then send this information to a locally installed LLM using Ollama's API and generate a recommendation for the crop.

# The Algorithm

This re-trained ResNet-18 model was created on Jetson Nano and trained on a dataset of 42 different possible diseases for various common crops. It uses imagenet to classify each image that is imputed. 

# Running This Project

Make sure that both the Jetson Inference library and Python3 are installed on your Jetson Nano.

**Ollama also has to be installed for the ai integration to work, see: https://www.jetson-ai-lab.com/tutorials/ollama/**

SSH into your Orin Nano

# Clone the repository: 

```

   $ git clone https://github.com/aj-abarca/crop_health/

```

# Go into the directory:

```

   $ cd crop_health

```

# Run the docker container:

```

   $ sudo bash run.sh

```

# Now, you can input an image:

```

   $ python3 crop_health.py (use either a link to an image or a path to a local file)

```

video: https://youtu.be/j35hlLHfdNo
