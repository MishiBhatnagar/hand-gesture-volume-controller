# 🖐️ Hand Gesture Volume Controller

Control your computer's volume using hand gestures captured through your webcam!

## ✨ Features

- 🎯 **Real-time hand tracking** using MediaPipe (21 landmarks, 25-30 FPS)
- 🔇 **Touchless volume control** - pinch to lower, spread to increase
- 📊 **Visual feedback** with volume bar, percentage, and distance display
- 🖥️ **Cross-platform** support (macOS, Windows, Linux)
- ⚡ **Smooth transitions** with exponential moving average filter

## 🎮 How It Works

1. Show your hand to the webcam
2. **Pinch thumb & index finger** → Volume decreases
3. **Spread fingers apart** → Volume increases
4. Press `Q` to quit, `R` to reset volume

## 📸 Demo

┌─────────────────────────────────────────────────────────────┐
│ │
│ Press 'Q' to quit | 'R' to reset │
│ │
│ Volume: 65% │
│ Distance: 95px │
│ │
│ ┌─┐ │
│ │█│ ●───● │
│ │█│ (thumb)(index) │
│ │█│ │
│ │█│ ● ● ● ● ● │
│ │█│ ● ● │
│ │█│ ● Hand ● │
│ │█│ ● ● │
│ │█│ ● ● ● ● ● │
│ └─┘ │
│ Volume Bar │
│ │
└─────────────────────────────────────────────────────────────┘

text

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🎯 **Real-time Hand Tracking** | Detects 21 hand landmarks at 25-30 FPS |
| 🔇 **Touchless Volume Control** | Pinch to lower, spread to increase volume |
| 📊 **Visual Feedback** | Volume bar, percentage, and distance display |
| 🖥️ **Cross-Platform** | Works on macOS, Windows, and Linux |
| ⚡ **Smooth Transitions** | Exponential moving average filter reduces jitter |
| 🎨 **Visual Overlay** | Hand skeleton, fingertip circles, and connecting lines |

## 🎮 How It Works
┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐
│ Webcam │───▶│ MediaPipe │───▶│ Distance │───▶│ Volume │
│ Capture │ │ Hand │ │ Calculate │ │ Control │
│ │ │ Detection │ │ │ │ │
└─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘
│
▼
┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐
│ User │◀───│ Visual │◀───│ Smoothing │◀───│ Volume │
│ Sees │ │ Feedback │ │ Filter │ │ Value │
│ Output │ │ Display │ │ (EMA) │ │ (0-100%) │
└─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘

text

### The 21 Hand Landmarks Detected
8 ───────── 12 ───────── 16 ───────── 20
│ │ │ │
7 11 15 19
│ │ │ │
6 10 14 18
│ │ │ │
5 9 13 17
│ │ │ │
4 ───────────┼────────────┼────────────┘
│ │ │
3 2 1
└────────────┴────────────┴────────────── 0 (Wrist)

text

- **Landmark 4**: Thumb tip 👆
- **Landmark 8**: Index finger tip ☝️
- Distance between these controls the volume!

## 🛠️ Tech Stack

| Category | Technology | Version | Purpose |
|----------|------------|---------|---------|
| **Language** | Python | 3.9+ | Core programming |
| **Computer Vision** | OpenCV | 4.8.1 | Video capture, image processing, display |
| **Machine Learning** | MediaPipe | 0.10.9 | Hand landmark detection (21 points) |
| **Numerical Computing** | NumPy | 1.24.3 | Mathematical operations, interpolation |
| **Volume Control (macOS)** | osascript | Built-in | AppleScript volume control |
| **Volume Control (Windows)** | PyCaw | 20230407 | Windows Core Audio API |
| **Volume Control (Linux)** | pulsectl | Latest | PulseAudio control |

## 📦 Installation

### Prerequisites

- ✅ Python 3.9 or higher
- ✅ Webcam (built-in or external)
- ✅ Git (optional, for cloning)
- ✅ 500MB free disk space

### Step 1: Clone or Download

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/hand-gesture-volume-controller.git
cd hand-gesture-volume-controller

# Or download manually from GitHub
