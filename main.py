import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from views.dashboard import show_dashboard

if __name__ == "__main__":
    show_dashboard()
