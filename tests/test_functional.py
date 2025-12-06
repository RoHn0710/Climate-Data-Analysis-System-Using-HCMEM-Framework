import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))  # enable importing modules

from main import main

def test_functional_main():
    """Functional test: Run the full Climate Data Analysis workflow."""
    print("\n🚀 Running Functional Test (Full System)...")

    try:
        main()
        print("✅ Functional Test Passed: System executed end-to-end successfully!")
    except Exception as e:
        print(f"❌ Functional Test Failed: {e}")
        raise

if __name__ == "__main__":
    test_functional_main()
    