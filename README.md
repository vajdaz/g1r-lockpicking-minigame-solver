# Gothic 1 Remake Lockpicking Minigame Solver

## Introduction
This tool is a puzzle solver for the logic-based lockpicking minigame in the **Gothic 1 Remake**. In the game, you are presented with a series of interconnected sliding plates (wafers), each containing seven holes. The goal is to align the pin on every plate into the center hole (position 0). 

Because the plates are interconnected, moving one plate will often cause others to shift simultaneously—either in the same or opposite direction. Since lockpicks have limited durability and break if you hit the edge of the lock, finding the correct sequence of moves can be extremely challenging. This Python tool uses a Breadth-First Search (BFS) algorithm to calculate the absolute shortest sequence of safe moves to unlock any chest.

## Getting Started

### Prerequisites
To run this tool, you need to have **Python** installed on your computer. You can download it from [python.org](https://www.python.org/downloads/).

### Setup
Absolute beginners can follow these steps to run the tool:

1. Open your terminal or command prompt.
2. Navigate to the folder containing this tool.
3. Install the required `PyYAML` library by running:
   ```bash
   pip install pyyaml
   ```
   *(Note: Depending on your system, you might need to use `pip3` instead of `pip`, or install it inside a virtual environment).*

### Running the tool
Run the script by passing your lock configuration file as an argument:
```bash
python solver.py your_lock.yaml
```
*(Use `python3` instead of `python` if you are on Mac/Linux).*

The tool will calculate the optimal sequence and output the exact steps you need to take in the game:
```
Found solution in 19 moves:
Step 1: Move wafer 1 right
Step 2: Move wafer 1 right
...
```

## Input YAML Format

To solve a lock, you need to describe its initial state and connections in a YAML file. 

- Each wafer has an `id` (usually 1, 2, 3...).
- The `pos` indicates the initial position of the pin, ranging from `-3` (far left) to `3` (far right), where `0` is the solved center.
- `same_dir` lists the IDs of any other wafers that move in the **same direction** when you move this wafer.
- `opposite_dir` lists the IDs of any other wafers that move in the **opposite direction** when you move this wafer.

Here is an example of what the file should look like:

```yaml
wafers:
- id: 1
  pos: -3
  opposite_dir: [6]
- id: 2
  pos: -3
  opposite_dir: [6]
- id: 3
  pos: -2
- id: 4
  pos: -2
  same_dir: [3]
- id: 5
  pos: 2
  same_dir: [2]
  opposite_dir: [4]
- id: 6
  pos: 1
```

## License

Copyright (c) 2026

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
