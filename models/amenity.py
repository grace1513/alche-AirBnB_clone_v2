#!/usr/bin/python3
"""Amenity module for the HBNB project"""

from sqlalchemy import Column, String

from models.base_model import Base, BaseModel


class Amenity(BaseModel, Base):
    """Amenity class"""

    __tablename__ = 'amenities'

    name = Column(String(128), nullable=False)
