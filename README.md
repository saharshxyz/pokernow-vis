# PokerNow Stack Visualizer

This project provides a Python script to parse and visualize player stack sizes from a [PokerNow.club](https://www.pokernow.club/) game log. It reads the log data, processes the relevant entries, and generates a line graph that plots each player's chip stack over the course of the game.

## Features

- Parses player stack information from a PokerNow CSV log file.
- Processes and transforms the data into a usable format using pandas.
- Generates a clear line graph visualizing stack changes for each player over time (by hand number).

## Prerequisites

Before you begin, ensure you have the following installed on your system:

- Python 3.8 or newer
- pip or uv (Python package installer)

## Setup and Installation

1.  **Clone the Repository**
    To get a local copy up and running, clone this repository (or download the files).

    ```sh
    git clone github.com/saharshxyz/pokernow-vis
    cd pokernow-vis
    ```

2.  **Create and Activate a Virtual Environment**
    It is highly recommended to create a virtual environment to manage project dependencies.
    - **Windows:**
      ```sh
      python -m venv .venv
      .\.venv\Scripts\activate
      ```
    - **macOS / Linux:**
      ```sh
      python3 -m venv .venv
      source .venv/bin/activate
      ```

3.  **Install Dependencies**
    Install the required Python packages using the `requirements.txt` file.
    ```sh
    pip install -r requirements.txt
    ```

## How to Run

1.  **Get Your Data**
    Download the "Full Game Log" as a CSV file from your game on PokerNow.club.

2.  **Prepare the Data File**
    Place the downloaded CSV file into the root directory of this project and **rename it to `data.csv`**.

3.  **Execute the Script**
    Run the `vis.py` script from your terminal.
    ```sh
    python vis.py
    ```
    Upon execution, the script will first print the first five rows of the processed data to your terminal. Then, a new window will open displaying the plot of player stacks over time.