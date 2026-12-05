from contextlib import asynccontextmanager

# from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
# from sqlalchemy.orm import Session

from config.db_config import Settings

from typing import Annotated

settings = Settings()

engine = create_async_engine(str(settings.postgres_url))
# sa_engine = create_engine(
# 	"postgresql+psycopg://postgres:123456@localhost:5432/postgres",
# 	echo=True,
# )
# sess_mkr = sessionmaker(sa_engine)
sessfactory = async_sessionmaker(engine, expire_on_commit=False)

@asynccontextmanager
async def get_session():
	session: AsyncSession = AsyncSession(engine, expire_on_commit=False)
	try:
		yield session
		await session.commit()
	except Exception:
		await session.rollback()
		raise
	finally:
		await session.close()

async def get_session_rw():
	async with AsyncSession(engine, expire_on_commit=False) as sess:
		try:
			yield sess
			await sess.commit()
		except Exception as ex:
			await sess.rollback()
			raise
		finally:
			sess.close()

async def get_session_ro():
	async with AsyncSession(engine, expire_on_commit=False) as sess:
		try:
			yield sess
		except Exception as ex:
			await sess.rollback()
			raise
		finally:
			sess.close()

async def get_db() -> AsyncSession:
	async with get_session() as sess:
		yield sess
# get_injector = Annotated[Session, Depends(mksess)]