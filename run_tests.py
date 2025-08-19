import pytest
import sys
import os

def run_tests():
    """Run all tests with pytest"""
    # Add current directory to path
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    
    # Run pytest with verbose output
    exit_code = pytest.main([
        'test_youtube_summarizer.py',
        '-v',  # verbose output
        '--tb=short',  # short traceback format
        '--color=yes',  # colored output
    ])
    
    return exit_code

if __name__ == '__main__':
    exit_code = run_tests()
    sys.exit(exit_code)
