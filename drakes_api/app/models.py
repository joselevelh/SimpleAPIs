from typing import List, Optional

from bson import ObjectId
from pydantic import BaseModel, Field


class FilterParams(BaseModel):
    tags: List[str]


class ProductLink(BaseModel):
    image: str  # A url from the lookbook's images
    products: List[str]  # Handles of the products shown with that image


class Lookbook(BaseModel):
    id: str = Field(alias="_id")  # Maps MongoDB's _id to id
    lookbook_name: str
    tags: List[str]
    images: List[str]
    product_links: List[ProductLink] = []  # Older lookbooks don't have this field

    class Config:
        populate_by_name = True
        json_schema_extra = {
            "example": {
                "lookbook_name": "spring-summer-2017-lookbook",
                "tags": ["spring-summer", "2017", "casual", "menswear"],
                "images": ["/images/spring-summer-2017-lookbook/image_3.jpg",
                           "/images/spring-summer-2017-lookbook/image_1.jpg"]}
        }


class LookbookResponse(BaseModel):
    lookbooks_list: list[Lookbook]
    has_more: bool
    next_cursor: str


class Product(BaseModel):
    handle: str
    title: Optional[str] = None
    images: List[str]  # Product photos in the bucket
