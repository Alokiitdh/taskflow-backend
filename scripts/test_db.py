import asyncio

from sqlalchemy import text

from app.db.session import engine


async def test_connection():

    try:
        async with engine.connect() as connection:

            result = await connection.execute(
                text("""
                    SELECT
                        current_database() AS database,
                        current_user AS username,
                        current_schema() AS schema,
                        version() AS version
                """)
            )

            row = result.mappings().one()

            print("\nDatabase connection successful!")
            print(f"Database: {row['database']}")
            print(f"User: {row['username']}")
            print(f"Schema: {row['schema']}")
            print(f"Version: {row['version']}")

    finally:
        await engine.dispose()


if __name__ == "__main__":
    asyncio.run(test_connection())