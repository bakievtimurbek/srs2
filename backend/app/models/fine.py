from sqlalchemy import Column, Integer, ForeignKey, Float, Boolean
from sqlalchemy.orm import relationship
from ..database import Base


class Fine(Base):
    __tablename__ = "fines"

    id_fine = Column(Integer, primary_key=True, index=True)
    id_issue = Column(Integer, ForeignKey("issues.id_issue", ondelete="CASCADE"), nullable=False)
    amount = Column(Float, nullable=False)
    paid = Column(Boolean, default=False)

    # Relationships
    issue = relationship("Issue", back_populates="fines")
