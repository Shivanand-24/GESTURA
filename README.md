\# GESTURA



\### AI-Powered Touchless Human-Computer Interaction



GESTURA is a Python-based computer vision project designed to explore touchless computer interaction using hand tracking and gesture recognition.



The project uses OpenCV and Google's MediaPipe Tasks API to detect and track hand landmarks through a webcam. Its long-term goal is to enable natural, touchless desktop control.



\## Current Features



\- Real-time webcam input.

\- Hand detection using MediaPipe Hand Landmarker.

\- Tracking of up to two hands.

\- Detection of 21 landmarks per hand.

\- Hand skeleton visualization.

\- Left/right hand identification.

\- Exponential moving average landmark smoothing.

\- Mirrored camera preview.

\- Live FPS and tracking-status display.

\- Graceful camera cleanup.



\## Technology Stack



\- Python

\- OpenCV

\- MediaPipe Tasks

\- NumPy



\## Project Structure



```text

GESTURA/

â”œâ”€â”€ models/

â”‚   â””â”€â”€ hand\_landmarker.task

â”œâ”€â”€ camera\_test.py

â”œâ”€â”€ hand\_tracking.py

â”œâ”€â”€ requirements.txt

â”œâ”€â”€ .gitignore

â””â”€â”€ README.md

```



The MediaPipe model and Python virtual environment are excluded from Git.



\## Installation



\### 1. Clone the repository



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

cd GESTURA

```



\### 2. Create a virtual environment



```bash

python -m venv .venv

```



\### 3. Activate the environment



Windows PowerShell:



```powershell

.\\.venv\\Scripts\\Activate.ps1

```



\### 4. Install dependencies



```bash

python -m pip install -r requirements.txt

```



\## Model Setup



GESTURA requires the MediaPipe Hand Landmarker model.



Create a `models` directory:



```powershell

New-Item -ItemType Directory -Force models

```



Download the official model:



\[MediaPipe Hand Landmarker Model](https://storage.googleapis.com/mediapipe-models/hand\_landmarker/hand\_landmarker/float16/1/hand\_landmarker.task)



Save the downloaded file as:



```text

models/hand\_landmarker.task

```



\## Running the Application



\### Test webcam access



```bash

python camera\_test.py

```



\### Start hand tracking



```bash

python hand\_tracking.py

```



Press \*\*Q\*\* to close the application.



\## Requirements



\- Python 3.12

\- A working webcam

\- Windows or another compatible desktop environment

\- Internet access for initial dependency and model downloads



\## Development Roadmap



\- \[x] Python project setup

\- \[x] Webcam integration

\- \[x] MediaPipe hand tracking

\- \[x] Landmark visualization

\- \[x] Landmark smoothing

\- \[x] FPS monitoring

\- \[ ] Gesture recognition and classification

\- \[ ] Gesture stabilization and debouncing

\- \[ ] Touchless scrolling engine

\- \[ ] CustomTkinter desktop dashboard

\- \[ ] User-configurable gesture controls

\- \[ ] Application packaging and documentation improvements



\## Project Status



\*\*Currently under active development.\*\*



GESTURA is being developed incrementally, with an emphasis on reliable gesture detection, smooth interaction, maintainable code, and a professional desktop experience.



\## License



To be determined.
