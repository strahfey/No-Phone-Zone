# No-Phone-Zone
A simple python script that uses a webcam and YOLOv8 to detect when you pick up your phone.


## How It Works
1. Open CV captures frames from the webcam.
2. Each frame is passed to a pretrained YOLOv8 model
3. If the model detects a 'cell-phone' with more that 40% confidence, the script will flag it.
4. The result is boxed on the live webcam.


## Installation
```bash
git clone https://github.com/strahfey/No-Phone-Zone.git
```

## How to use
```bash
python No-Phone-Zone
```

## How to quit 
**Press 'q' to quit the script.**
