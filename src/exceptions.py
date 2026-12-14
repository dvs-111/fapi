from fastapi import HTTPException, status

class ExcUserNotFound(HTTPException):
	def __init__(self, status_code, detail = None, headers = None):
		super().__init__(status_code=status.HTTP_404_NOT_FOUND, detail="No such user" if detail is None else detail, headers=headers)

class ExcUserExists(HTTPException):
	def __init__(self, status_code, detail = None, headers = None):
		super().__init__(status_code=status.HTTP_409_CONFLICT, detail="This user exists" if detail is None else detail, headers=headers)