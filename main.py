from src.main import main, enable_testing_mode
from src.processing_log import clear_processing_log
import asyncio

if __name__ == "__main__":
    clear_processing_log()
    print("[✓] Processing log cleared - ready for new session")
    asyncio.run(main())
