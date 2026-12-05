from sqlalchemy import create_engine, Column, String, Integer, ForeignKey, Date, Numeric, DateTime
from sqlalchemy.orm import sessionmaker, relationship, declarative_base
from pathlib import Path


DB_PATH = Path(__file__).resolve().parent.parent / "Halvoria_Pharma_Campaign.db"
engine = create_engine(f"sqlite:///{DB_PATH.as_posix()}", echo=False)
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()



# Models
class Product(Base):
    __tablename__ = "products"

    product_id = Column(String, primary_key=True)
    product_name = Column(String, nullable=False)
    category = Column(String, nullable=False)
    form = Column(String, nullable=False)
    active_ingredient = Column(String, nullable=False)
    launch_date = Column(Date, nullable=False)

    # Relationship with Product
    campaigns = relationship('Campaign', back_populates='product')


class Campaign(Base):
    __tablename__ = "campaigns"

    campaign_id = Column(String, primary_key=True)
    product_id = Column(String, ForeignKey('products.product_id'), nullable=False)

    campaign_name = Column(String, nullable=False)

    # Data inconsistency
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)

    # Data inconsistency
    budget_eur = Column(Numeric(12, 2), nullable=False)
    target_age = Column(String, nullable=False)

    product = relationship('Product', back_populates='campaigns')
    posts = relationship('Post', back_populates='campaign')



class Post(Base):
    __tablename__ = "posts"

    post_id = Column(String, primary_key=True)
    campaign_id = Column(String, ForeignKey('campaigns.campaign_id'), nullable=False)

    platform = Column(String, nullable=False)

    # Data inconsistency
    published_at = Column(DateTime, nullable=False)

    impressions = Column(Integer, nullable=True)
    likes = Column(Integer, nullable=False)

    campaign = relationship('Campaign', back_populates='posts')
    comments = relationship('Comment', back_populates='post')


class Comment(Base):
    __tablename__ = "comments"

    comment_id = Column(String, primary_key=True)
    post_id = Column(String, ForeignKey('posts.post_id'), nullable=False)

    author_handle = Column(String, nullable=False)

    # Data inconsistency
    created_at = Column(DateTime, nullable=False)
    edited_at = Column(DateTime, nullable=True)

    comment_text = Column(String, nullable=True)
    likes = Column(Integer, nullable=False)

    post = relationship('Post', back_populates='comments')



# Create all tables
Base.metadata.create_all(engine)
