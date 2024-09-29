# IsaacGPT

IsaacGPT is an innovative project that integrates a robotic arm with Large Language Models (LLMs) and computer vision to perform various object identification and manipulation tasks. The system aims to simulate and later implement real-world interactions by combining the power of NVIDIA's Isaac Sim and GPT technology.

## Project Overview

IsaacGPT focuses on solving core technology problems by building a versatile robotic arm that can:
- Recognize and identify objects (e.g., edible vs. non-edible items).
- Manipulate objects in its environment based on the classification.
- Prompt the LLM to analyze visual data and make decisions.

The simulation will be performed in NVIDIA Isaac Sim, with the goal of eventually building a hardware prototype.

### Key Features

- **Object Recognition**: Using computer vision to identify objects within a defined space.
- **Natural Language Processing**: Integration with GPT to classify objects and interact with commands.
- **Robotic Manipulation**: The robotic arm is designed to point to or pick up the correct object, based on GPT analysis.

## Project Components

- **Robotic Arm**: Simulated and controlled in Isaac Sim.
- **Webcam Data**: Image data captured from a webcam is processed and classified.
- **Large Language Model**: Used to analyze and identify edible objects in real-time.
- **Computer Vision**: Core to object detection and recognition tasks.

## Installation

1. Clone the repository:
    ```bash
    git clone https://github.com/username/isaacgpt.git
    cd isaacgpt
    ```

2. Create a virtual environment using Conda:
    ```bash
    conda create --name isaacgpt python=3.10
    conda activate isaacgpt
    ```

3. Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

4. Set up NVIDIA Isaac Sim (instructions available in the NVIDIA documentation).

## Usage

1. Launch the simulation in Isaac Sim.
2. Place objects within the defined space captured by the webcam.
3. Run the `isaacgpt.py` script to start the process:
    ```bash
    python isaacgpt.py
    ```
4. The robotic arm will identify and interact with the object, based on GPT's analysis.

## Roadmap

- [ ] Complete simulation in Isaac Sim.
- [ ] Build a hardware prototype.
- [ ] Improve LLM integration for more complex tasks.
- [ ] Extend object recognition capabilities.

## Contributing

Contributions are welcome! Please submit a pull request or open an issue for any suggestions or improvements.

## License

This project is licensed under the MIT License. See the `LICENSE` file for more details.

## Contact

For questions or feedback, reach out to the project maintainer at [abhit999@gmail.com](mailto:abhit999@gmail.com).
