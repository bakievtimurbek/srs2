from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class IssueBase(BaseModel):
    id_user: int
    id_copy: int


class IssueCreate(IssueBase):
    pass


class IssueUpdate(BaseModel):
    return_date: Optional[datetime] = None
    status: Optional[str] = None


class IssueResponse(IssueBase):
    id_issue: int
    issue_date: datetime
    return_date: Optional[datetime]
    status: str

    class Config:
        from_attributes = True
