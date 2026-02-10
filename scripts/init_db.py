import asyncio
import asyncpg
import sys
import os

# Add parent dir to sys.path to import app
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.config import settings

async def create_database():
    try:
        sys_conn = await asyncpg.connect(
            user=settings.POSTGRES_USER,
            password=settings.POSTGRES_PASSWORD,
            host=settings.POSTGRES_SERVER,
            port=settings.POSTGRES_PORT,
            database='postgres'
        )
        exists = await sys_conn.fetchval(f"SELECT 1 FROM pg_database WHERE datname = '{settings.POSTGRES_DB}'")
        if not exists:
            # CREATE DATABASE cannot run in a transaction block
            # asyncpg doesn't support autocommit in connection, so we close and open without transaction if possible
            # But asyncpg connect is not in transaction by default.
            # However, execute might imply transaction.
            # Actually asyncpg requires separate connection for CREATE DATABASE or specific isolation level.
            await sys_conn.close()
            
            # Using basic psycopg2 defaults style or just connect to template1
            # Let's try to execute directly. asyncpg handles it usually unless in transaction.
            # But CREATE DATABASE cannot be executed inside a transaction block.
            sys_conn = await asyncpg.connect(
                user=settings.POSTGRES_USER,
                password=settings.POSTGRES_PASSWORD,
                host=settings.POSTGRES_SERVER,
                port=settings.POSTGRES_PORT,
                database='postgres'
            )
            # This is tricky with asyncpg.
            # The easier way for one-off script is to ignore transaction.
            # But simpler: use subprocess to call createdb if locally available, or
            # use a raw connection.
            
            print(f"Creating database {settings.POSTGRES_DB}...")
            # We can't use parameters for database name in CREATE DATABASE
            await sys_conn.execute(f'CREATE DATABASE "{settings.POSTGRES_DB}"')
            print(f"Database {settings.POSTGRES_DB} created.")
        else:
            print(f"Database {settings.POSTGRES_DB} already exists.")
        await sys_conn.close()
    except Exception as e:
        print(f"Error checking/creating database: {e}")

if __name__ == "__main__":
    if os.name == 'nt':
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    asyncio.run(create_database())
