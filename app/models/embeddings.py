from sqlalchemy import Column, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from pgvector.sqlalchemy import Vector
from app.database import Base


class CompanyEmbedding(Base):
    __tablename__ = "company_embeddings"
    
    company_id = Column(UUID(as_uuid=True), ForeignKey("companies.id", ondelete="CASCADE"), primary_key=True)
    embedding = Column(Vector(1536), nullable=True)

