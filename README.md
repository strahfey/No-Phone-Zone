# No-Phone-Zone
A simple python script that uses a webcam and YOLOv8 to detect when you pick up your phone.

## Purpose
Phones nowadays are the biggest threat to students. No-Phone-Zone helps you stay focused by using your webcam to alert if you're using a phone.


## How It Works
1. Open CV captures frames from the webcam.
2. Each frame is passed to a pretrained YOLOv8 model
3. If the model detects a 'cell-phone' with more that 40% confidence, the script will flag it.
4. The result is boxed on the live webcam.


## Installation
```bash
git clone https://github.com/strahfey/No-Phone-Zone.git
cd No-Phone-Zone
pip install ultralytics opencv-python pygame-ce

```
## Audio Setup
The alert sound is not included in this repository, so you need to add your own audio.
1. Pick a short audio clip
2. Save it in the same folder as `No-Phone-Zone` and name it as `alert.mp3`. 
3. To use a different filename or format, update the audio path in the code.
   
## How to use
```bash
python No-Phone-Zone.py
```

## How to quit 
**Press 'q' to quit the script.**
