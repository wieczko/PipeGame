# 🎲 PipeGame

A modern party game app with beautiful macOS design. Spin the bottle to select a random player and get them challenging tasks!

## Main application

`butelka.py` is the main application and entry point. Run it from the project folder:

```bash
source venv/bin/activate
python3 butelka.py
```

Or use the launcher, which creates the virtual environment and installs dependencies:

```bash
./run.sh
```

## 🎨 Design Features

The app has been redesigned with a modern macOS aesthetic:

- **Light, Clean Interface**: Uses a professional light gray background with white cards and subtle shadows
- **Apple-Inspired Colors**: Modern color palette featuring Apple's blue (#0071E3) and complementary accent colors
- **SF Pro Display Font**: Native macOS typography for a polished look
- **Smooth Interactions**: Flat design with rounded corners and smooth button transitions
- **Better Visual Hierarchy**: Improved text contrast and sizing for better readability

### Color Scheme
- Primary Background: Light gray (#F5F5F7)
- Cards/Panels: Pure white (#FFFFFF)
- Primary Text: Dark (#1D1D1F)
- Secondary Text: Gray (#86868B)
- Accent Colors:
  - Primary: Apple Blue (#0071E3)
  - Success: Green (#34C759)
  - Danger: Red (#FF3B30)
  - Warning: Orange (#FF9500)

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- macOS

### Installation

1. **Set up virtual environment** (one-time setup):
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

2. **Run the app**:
```bash
source venv/bin/activate
python3 butelka.py
```

## 📖 How to Use

1. **Enter Player Names**: Type names separated by commas (e.g., "Alice, Bob, Charlie")
2. **Click "Wczytaj graczy"** (Load Players) to confirm the player list
3. **Select a Category**: Choose from different question categories or add your own
4. **Click "LOSUJ!"** (Spin) to spin the bottle and get a random player and task
5. **Reset**: Use "Resetuj" to clear the game and start over

## ✨ Features

- 🎯 **Bottle Animation** - Spin the bottle to select a player
- 🔥 **PIPE ANIMATION** - NEW! Spin a crack pipe to select a player
- 📚 Multiple question categories (Default, Hard, Erotic)
- ➕ Add custom categories and questions
- 🎨 Modern, beautiful UI with smooth animations
- 💾 Persistent question database
- 🎮 Switch between animations anytime!

## 🏗️ Architecture

- `butelka.py` - Main application interface
- `bottle_animation.py` - Animated bottle and graphics
- `questions_db.py` - Question database and category management

## 💡 Tips

- SF Pro Display font is recommended for the best macOS experience
- The app scales beautifully to different window sizes
- Use the "Dodaj pytanie" button to add custom challenges
- Categories can be created on the fly during gameplay

Enjoy the game! 🎉
