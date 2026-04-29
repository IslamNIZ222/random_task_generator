#!/usr/bin/env python3
"""
Random Task Generator - Never be bored again!
Author: [Your Name]
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from controllers.controller import Controller

def main():
    """Main entry point"""
    try:
        app = Controller()
        app.run()
    except KeyboardInterrupt:
        print("\n\nInterrupted by user. Goodbye!")
    except Exception as e:
        print(f"\nUnexpected error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()