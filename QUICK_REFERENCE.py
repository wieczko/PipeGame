#!/usr/bin/env python3
"""
Quick Reference - Bottle Game Design Changes
==============================================

To launch the app, simply run:

    ./run.sh

OR manually:

    source venv/bin/activate
    python3 butelka.py

MAJOR CHANGES:
==============

✨ Design System
  • Modern macOS light theme (#F5F5F7 background)
  • Apple-blue accents (#0071E3)
  • SF Pro Display typography
  • Flat, clean design with subtle shadows
  • Professional white cards

🎨 Colors Updated
  Before                          After
  ─────────────────────────────────────────────────
  #000000 Black background   →   #F5F5F7 Light Gray
  #1a1a1a Dark frames        →   #FFFFFF White cards
  #FFFFFF White text         →   #1D1D1F Dark text
  #27ae60 Green button       →   #34C759 Apple Green
  #e74c3c Red button         →   #FF3B30 Apple Red

📝 Fonts
  Before: Helvetica (generic)
  After: SF Pro Display (Apple native)

🎯 Buttons
  • Flat design (no 3D effects)
  • Smooth color transitions
  • Better hover states
  • Professional appearance

📊 Layout
  • Better spacing & breathing room
  • Subtle shadows for depth
  • Improved visual hierarchy
  • Responsive to window size

💾 Files Modified
  ✓ butelka.py               Main app UI
  ✓ bottle_animation.py      Bottle graphics
  ✓ run.sh                   Launch script
  ✓ requirements.txt         Dependencies
  ✓ README.md                Quick start
  ✓ DESIGN_GUIDE.md          Design details

🎮 Game Features (Unchanged)
  ✓ Spin the bottle animation
  ✓ Random player selection
  ✓ Multiple question categories
  ✓ Add custom questions
  ✓ Beautiful new look!

? Need Help?
  1. Read: README.md (quick start)
  2. Learn: DESIGN_GUIDE.md (detailed design)
  3. Run: ./run.sh (launch the app)

Enjoy your beautiful new Bottle Game! 🎲
"""

if __name__ == "__main__":
    print(__doc__)

