#!/usr/bin/env python3

"""
Test script to verify that PywinautoLibrary can be imported and used correctly.
"""

import sys

# Add the src directory to the path so we can import the library
sys.path.insert(0, "src")

# Import the library
try:
    from PywinautoLibrary import PywinautoLibrary

    print("✓ Successfully imported PywinautoLibrary")
except ImportError as e:
    print(f"✗ Failed to import PywinautoLibrary: {e}")
    sys.exit(1)

# Test creating an instance of the library
try:
    library = PywinautoLibrary()
    print("✓ Successfully created PywinautoLibrary instance")
except Exception as e:
    print(f"✗ Failed to create PywinautoLibrary instance: {e}")
    sys.exit(1)

# Test getting the library version
try:
    version = PywinautoLibrary.ROBOT_LIBRARY_VERSION
    print(f"✓ Successfully got library version: {version}")
except Exception as e:
    print(f"✗ Failed to get library version: {e}")
    sys.exit(1)

# Test getting all available keywords
try:
    keywords = library.get_keyword_names()
    print(f"✓ Successfully got {len(keywords)} keywords")
    # Print first 10 keywords as a sample
    print(f"  Sample keywords: {keywords[:10]}")
except Exception as e:
    print(f"✗ Failed to get keyword names: {e}")
    sys.exit(1)

# Test getting keyword documentation with correct name
try:
    # Use the first keyword from the list
    if keywords:
        doc = library.get_keyword_documentation(keywords[0])
        print(f"✓ Successfully got documentation for keyword '{keywords[0]}'")
except Exception as e:
    print(f"✗ Failed to get keyword documentation: {e}")
    sys.exit(1)

print("\nAll tests passed! PywinautoLibrary is working correctly.")
