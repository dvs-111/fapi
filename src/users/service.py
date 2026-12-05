from sqlalchemy import select, delete, insert, update, and_, or_
from typing import Annotated
from config.db_helper import get_session, AsyncSession
from users.models import User
from users.schemas import PdUserPost, PdUserOut

class UserService:
	def __init__(self, db: AsyncSession):
		self.db = db

	async def mk(self, new_user: PdUserPost):
		u = User(**new_user.model_dump())
		self.db.add(u)
		await self.db.commit()
		await self.db.refresh(u)
		return u

	async def rm(self, uid):
		res = await self.db.execute(select(User).filter(User.id == uid))
		user = res.scalar_one_or_none()
		if not user:
			raise Exception("User not fount")

		await self.db.delete(user)
		await self.db.commit()

	async def ls(self):
		res = await self.db.execute(select(User))
		res = res.scalars().partitions(100)
		out = []
		for i in res:
			out.extend(u for u in i)
		return out

	async def cat(self, uid):
		res = await self.db.execute(select(User).filter(User.id == uid))
		user = res.scalar_one_or_none()
		if not user:
			raise Exception("User not found")
		return user
		
