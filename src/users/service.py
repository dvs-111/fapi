from sqlalchemy import select, delete, insert, update, and_, or_
from typing import Annotated
from config.db_helper import get_session, AsyncSession
from users.models import User
from users.schemas import PdUserPost, PdUserOut
from users.repo import UserRepo

class UserService:
	def __init__(self, db: AsyncSession):
		self.db = db
		self.ur = UserRepo(self.db)

	async def make(self, new_user: PdUserPost):
		u = User(**new_user.model_dump())
		return await self.ur.add(u)

	async def remove(self, uid):
		await self.ur.remove(uid)

	async def lst(self):
		return await self.ur.lst()

	async def get(self, uid):
		return await self.ur.get(uid)
		
