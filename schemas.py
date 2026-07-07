from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class CartItems(BaseModel):
    cart_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    shade_id: Optional[Union[int, float]]=None
    quantity: int
    created_at_dt: Optional[Any]=None


class ReadCartItems(BaseModel):
    cart_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    shade_id: Optional[Union[int, float]]=None
    quantity: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Carts(BaseModel):
    user_id: Optional[Union[int, float]]=None
    session_id: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadCarts(BaseModel):
    user_id: Optional[Union[int, float]]=None
    session_id: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class EditorialArticles(BaseModel):
    title: str
    slug: str
    article_type: str
    hero_image_url: Optional[str]=None
    body_content: str
    author_name: Optional[str]=None
    published_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadEditorialArticles(BaseModel):
    title: str
    slug: str
    article_type: str
    hero_image_url: Optional[str]=None
    body_content: str
    author_name: Optional[str]=None
    published_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class EditorialProducts(BaseModel):
    article_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadEditorialProducts(BaseModel):
    article_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class OrderItems(BaseModel):
    order_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    shade_id: Optional[Union[int, float]]=None
    quantity: int
    unit_price: float
    created_at_dt: Optional[Any]=None


class ReadOrderItems(BaseModel):
    order_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    shade_id: Optional[Union[int, float]]=None
    quantity: int
    unit_price: float
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ProductImages(BaseModel):
    product_id: Optional[Union[int, float]]=None
    image_url: str
    alt_text: Optional[str]=None
    sort_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadProductImages(BaseModel):
    product_id: Optional[Union[int, float]]=None
    image_url: str
    alt_text: Optional[str]=None
    sort_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ProductShades(BaseModel):
    product_id: Optional[Union[int, float]]=None
    shade_name: str
    hex_code: str
    image_url: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProductShades(BaseModel):
    product_id: Optional[Union[int, float]]=None
    shade_name: str
    hex_code: str
    image_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    name: str
    slug: str
    description: Optional[str]=None
    ingredients: Optional[str]=None
    price: float
    compare_price: Optional[float]=None
    category: str
    is_bestseller: Optional[Union[int, float]]=None
    is_new: Optional[Union[int, float]]=None
    average_rating: Optional[float]=None
    review_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadProducts(BaseModel):
    name: str
    slug: str
    description: Optional[str]=None
    ingredients: Optional[str]=None
    price: float
    compare_price: Optional[float]=None
    category: str
    is_bestseller: Optional[Union[int, float]]=None
    is_new: Optional[Union[int, float]]=None
    average_rating: Optional[float]=None
    review_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PromoCodes(BaseModel):
    code: str
    discount_type: str
    discount_value: float
    is_active: Optional[Union[int, float]]=None
    expires_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadPromoCodes(BaseModel):
    code: str
    discount_type: str
    discount_value: float
    is_active: Optional[Union[int, float]]=None
    expires_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PurchaseOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    status: str
    subtotal: float
    discount_amount: Optional[float]=None
    shipping_cost: Optional[float]=None
    total: float
    shipping_address_text: str
    tracking_number: Optional[str]=None
    promo_code_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadPurchaseOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    status: str
    subtotal: float
    discount_amount: Optional[float]=None
    shipping_cost: Optional[float]=None
    total: float
    shipping_address_text: str
    tracking_number: Optional[str]=None
    promo_code_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Reviews(BaseModel):
    user_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    order_id: Optional[Union[int, float]]=None
    rating: int
    title: Optional[str]=None
    comment: Optional[str]=None
    is_verified_purchase: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadReviews(BaseModel):
    user_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    order_id: Optional[Union[int, float]]=None
    rating: int
    title: Optional[str]=None
    comment: Optional[str]=None
    is_verified_purchase: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserAddresses(BaseModel):
    user_id: Optional[Union[int, float]]=None
    address_line1: str
    address_line2: Optional[str]=None
    city: str
    state: str
    postal_code: str
    country: str
    is_default: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadUserAddresses(BaseModel):
    user_id: Optional[Union[int, float]]=None
    address_line1: str
    address_line2: Optional[str]=None
    city: str
    state: str
    postal_code: str
    country: str
    is_default: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    skin_tone: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    skin_tone: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Wishlists(BaseModel):
    user_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadWishlists(BaseModel):
    user_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutProductImagesId(BaseModel):
    id: str = Field(..., max_length=100)
    product_id: Optional[int]=None
    image_url: str = Field(..., max_length=255)
    alt_text: Optional[str]=None
    sort_order: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPromoCodesId(BaseModel):
    id: str = Field(..., max_length=100)
    code: str = Field(..., max_length=50)
    discount_type: str = Field(..., max_length=20)
    discount_value: Any = Field(...)
    is_active: Optional[int]=None
    expires_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProducts(BaseModel):
    name: str = Field(..., max_length=255)
    slug: str = Field(..., max_length=255)
    description: Optional[str]=None
    ingredients: Optional[str]=None
    price: Any = Field(...)
    compare_price: Optional[Any]=None
    category: str = Field(..., max_length=50)
    is_bestseller: Optional[Union[int, float]]=None
    is_new: Optional[Union[int, float]]=None
    average_rating: Optional[Any]=None
    review_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPurchaseOrdersId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    status: str = Field(..., max_length=50)
    subtotal: Any = Field(...)
    discount_amount: Optional[Any]=None
    shipping_cost: Optional[Any]=None
    total: Any = Field(...)
    shipping_address_text: str = Field(..., max_length=100)
    tracking_number: Optional[str]=None
    promo_code_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProductShades(BaseModel):
    product_id: Optional[Union[int, float]]=None
    shade_name: str = Field(..., max_length=100)
    hex_code: str = Field(..., max_length=7)
    image_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutWishlistsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostEditorialArticles(BaseModel):
    title: str = Field(..., max_length=255)
    slug: str = Field(..., max_length=255)
    article_type: str = Field(..., max_length=50)
    hero_image_url: Optional[str]=None
    body_content: str = Field(..., max_length=100)
    author_name: Optional[str]=None
    published_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCartItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    cart_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    shade_id: Optional[Union[int, float]]=None
    quantity: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductShadesId(BaseModel):
    id: str = Field(..., max_length=100)
    product_id: Optional[Union[int, float]]=None
    shade_name: str = Field(..., max_length=100)
    hex_code: str = Field(..., max_length=7)
    image_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    skin_tone: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrderItems(BaseModel):
    order_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    shade_id: Optional[Union[int, float]]=None
    quantity: Union[int, float] = Field(...)
    unit_price: Any = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutEditorialArticlesId(BaseModel):
    id: str = Field(..., max_length=100)
    title: str = Field(..., max_length=255)
    slug: str = Field(..., max_length=255)
    article_type: str = Field(..., max_length=50)
    hero_image_url: Optional[str]=None
    body_content: str = Field(..., max_length=100)
    author_name: Optional[str]=None
    published_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrderItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    order_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    shade_id: Optional[Union[int, float]]=None
    quantity: Union[int, float] = Field(...)
    unit_price: Any = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProductImages(BaseModel):
    product_id: Optional[Union[int, float]]=None
    image_url: str = Field(..., max_length=255)
    alt_text: Optional[str]=None
    sort_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    skin_tone: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCarts(BaseModel):
    user_id: Optional[Union[int, float]]=None
    session_id: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCartsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    session_id: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserAddresses(BaseModel):
    user_id: Optional[Union[int, float]]=None
    address_line1: str = Field(..., max_length=255)
    address_line2: Optional[str]=None
    city: str = Field(..., max_length=100)
    state: str = Field(..., max_length=100)
    postal_code: str = Field(..., max_length=20)
    country: str = Field(..., max_length=100)
    is_default: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserAddressesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    address_line1: str = Field(..., max_length=255)
    address_line2: Optional[str]=None
    city: str = Field(..., max_length=100)
    state: str = Field(..., max_length=100)
    postal_code: str = Field(..., max_length=20)
    country: str = Field(..., max_length=100)
    is_default: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPromoCodes(BaseModel):
    code: str = Field(..., max_length=50)
    discount_type: str = Field(..., max_length=20)
    discount_value: Any = Field(...)
    is_active: Optional[Union[int, float]]=None
    expires_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPurchaseOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    status: str = Field(..., max_length=50)
    subtotal: Any = Field(...)
    discount_amount: Optional[Any]=None
    shipping_cost: Optional[Any]=None
    total: Any = Field(...)
    shipping_address_text: str = Field(..., max_length=100)
    tracking_number: Optional[str]=None
    promo_code_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCartItems(BaseModel):
    cart_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    shade_id: Optional[Union[int, float]]=None
    quantity: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostWishlists(BaseModel):
    user_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReviews(BaseModel):
    user_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    order_id: Optional[Union[int, float]]=None
    rating: Union[int, float] = Field(...)
    title: Optional[str]=None
    comment: Optional[str]=None
    is_verified_purchase: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReviewsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    order_id: Optional[Union[int, float]]=None
    rating: Union[int, float] = Field(...)
    title: Optional[str]=None
    comment: Optional[str]=None
    is_verified_purchase: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostEditorialProducts(BaseModel):
    article_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutEditorialProductsId(BaseModel):
    id: str = Field(..., max_length=100)
    article_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductsId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=255)
    slug: str = Field(..., max_length=255)
    description: Optional[str]=None
    ingredients: Optional[str]=None
    price: Any = Field(...)
    compare_price: Optional[Any]=None
    category: str = Field(..., max_length=50)
    is_bestseller: Optional[Union[int, float]]=None
    is_new: Optional[Union[int, float]]=None
    average_rating: Optional[Any]=None
    review_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProductShadesIdQueryParams(BaseModel):
    """Query parameter validation for get_product_shades_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEditorialProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_editorial_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserAddressesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_addresses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePromoCodesIdQueryParams(BaseModel):
    """Query parameter validation for delete_promo_codes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWishlistsIdQueryParams(BaseModel):
    """Query parameter validation for delete_wishlists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCartItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_cart_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductImagesIdQueryParams(BaseModel):
    """Query parameter validation for get_product_images_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePurchaseOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_purchase_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCartsIdQueryParams(BaseModel):
    """Query parameter validation for get_carts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductShadesIdQueryParams(BaseModel):
    """Query parameter validation for delete_product_shades_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCartsIdQueryParams(BaseModel):
    """Query parameter validation for delete_carts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserAddressesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_addresses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPromoCodesIdQueryParams(BaseModel):
    """Query parameter validation for get_promo_codes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReviewsIdQueryParams(BaseModel):
    """Query parameter validation for get_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPurchaseOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_purchase_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEditorialArticlesIdQueryParams(BaseModel):
    """Query parameter validation for get_editorial_articles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCartItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_cart_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWishlistsIdQueryParams(BaseModel):
    """Query parameter validation for get_wishlists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReviewsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEditorialProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_editorial_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEditorialArticlesIdQueryParams(BaseModel):
    """Query parameter validation for delete_editorial_articles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductImagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_product_images_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
