#!/usr/bin/env python3
"""
Health Check for AI Tools Assignment
Run this script to verify everything is working
"""

def main():
    print("🧪 Running AI Tools Assignment Health Check...\n")
    
    # Test imports
    try:
        import tensorflow as tf
        import sklearn
        import spacy
        import matplotlib
        import pandas as pd
        print("✅ All imports successful")
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return
    
    # Test versions
    print(f"TensorFlow: {tf.__version__}")
    print(f"Scikit-learn: {sklearn.__version__}")
    
    # Test spaCy model
    try:
        nlp = spacy.load("en_core_web_sm")
        print("✅ spaCy model loaded")
    except:
        print("❌ spaCy model not loaded")
    
    print("\n🎯 Run individual task tests for detailed verification")

if __name__ == "__main__":
    main()