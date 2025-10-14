from app.infrastructure.telegram.bot import init_bot
from app.application.services.driver_cache_service import DriverCacheService
from app.application.services.driver_service import DriverService

def main():
    cache_service = DriverCacheService()

    import asyncio
    asyncio.run(cache_service.load())

    driver_service = DriverService(cache_service)
    init_bot(driver_service)

if __name__ == "__main__":
    main()

