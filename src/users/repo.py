from config.db_helper import AsyncSession
from users.models import User
from sqlalchemy import select, delete, insert, update, and_, or_
from exceptions import ExcUserNotFound

class UserRepo:
	def __init__(self, db: AsyncSession):
		self.db = db

	async def add(self, user: User) -> User:
		self.db.add(user)
		await self.db.commit()
		await self.db.refresh(user)
		return user

	async def get(self, uid) -> User:
		res = await self.db.execute(select(User).filter(User.id == uid))
		user = res.scalar_one_or_none()
		if not user:
			raise ExcUserNotFound
		return user

	async def remove(self, uid):
		user = await self.get(uid)
		await self.db.delete(user)
		await self.db.commit()

	async def lst(self):
		res = await self.db.execute(select(User))
		res = res.scalars().partitions(100)
		out = []
		for i in res:
			out.extend(u for u in i)
		return out