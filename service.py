from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from loguru import logger
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse, StreamingResponse
import models, schemas
import boto3
import jwt
from datetime import datetime, timezone, date, time
import requests
import math
import os
import json
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from agents import (
    Agent,
    Runner,
    RunConfig,
    ModelSettings,
    InputGuardrail,
    OutputGuardrail,
)
import agent_session_store as store


load_dotenv()


def convert_to_datetime(date_string):
    if isinstance(date_string, datetime):
        return date_string
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


class SessionStoreAdapter:

    def load_session(self, session_id: str) -> dict:
        return store.load_session_memory(session_id)

    def save_session(self, session_id: str, data: dict) -> None:
        store.save_session_memory(session_id, data)


_memory_adapter = SessionStoreAdapter()


async def agent_create_session(body: str):
    """Start a new chat session."""
    meta = store.create_session(title=body, session_id=body)
    return meta


async def agent_get_history(session_id: str):
    """Return the human-readable message history for a session."""
    if not store.get_session(session_id):
        raise HTTPException(404, "Session not found")
    messages = store.get_chat_history(session_id)
    return {"session_id": session_id, "messages": messages}


async def _agent_generate_title(
    first_message: str, run_config: RunConfig, agent: Agent
) -> str:
    """Ask the LLM for a short 4-word session title from the first user message."""
    try:
        result = await asyncio.wait_for(
            Runner.run(
                agent,
                f"Give a 4-word title (no quotes, no punctuation) that summarises this message: {first_message[:300]}",
                run_config=run_config,
            ),
            timeout=15,
        )
        title = str(result.final_output).strip()[:60]
        return title if title else first_message[:40]
    except Exception:
        return first_message[:40]


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request,
    db: Session,
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJrZXNoYXYuc2hhcm1hQG5vdm9zdGFjay5jb20iLCAidXNlcl9pZCI6ICI0NGFjNTA2NmRiODE0ZWZjYmI2ZDJlZDY1ZDRiYjk2OCIsICJvcmdfaWQiOiAiTkEiLCAic3RhdGUiOiAic2lnbnVwIiwgInJvbGVfbmFtZSI6ICJOQSIsICJyb2xlX2lkIjogIk5BIiwgInBsYW5faWQiOiAiMTEzIiwgImFjY291bnRfdmVyaWZpZWQiOiAiMSIsICJhY2NvdW50X3N0YXR1cyI6ICIwIiwgInVzZXJfbmFtZSI6ICI0NGFjNTA2NmRiODE0ZWZjYmI2ZDJlZDY1ZDRiYjk2OCIsICJzaWdudXBfcXVlc3Rpb24iOiAzLCAidG9rZW5fbGltaXQiOiBudWxsLCAidG9rZW5fdHlwZSI6ICJhY2Nlc3MiLCAiZXhwIjogMTc4NDAzMDczMiwgImV4cGlyeV90aW1lIjogMTc4NDAzMDczMn2GZvc1yEAZL1Zuskf7nD_DobOffh3yYF26zw3HYguADsPdpntQ-Ww7yIQs6ZxSsAUVuqzSNCo6UICQUlQsZjoO",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://api-release.beemerbenzbentley.site/sigma/api/v1/sso/auth/google/login?collection_id=coll_45b23b5634a1400285b78b584c6e4a62",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_product_shades_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ProductShades)
    query = query.filter(and_(models.ProductShades.id == id))

    product_shades_one = query.first()

    product_shades_one = (
        (
            product_shades_one.to_dict()
            if hasattr(product_shades_one, "to_dict")
            else vars(product_shades_one)
        )
        if product_shades_one
        else product_shades_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_shades_one": product_shades_one},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """lY7jFBGWpIyUa-u4SzDDYGuUSBfMuOCGER8lnrmJ-do="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def put_product_images_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProductImagesId,
):
    id: str = raw_data.id
    product_id: Union[int, float] = raw_data.product_id
    image_url: str = raw_data.image_url
    alt_text: str = raw_data.alt_text
    sort_order: Union[int, float] = raw_data.sort_order
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ProductImages)
    query = query.filter(and_(models.ProductImages.id == id))
    product_images_edited_record = query.first()

    if product_images_edited_record:
        for key, value in {
            "id": id,
            "alt_text": alt_text,
            "image_url": image_url,
            "product_id": product_id,
            "sort_order": sort_order,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(product_images_edited_record, key, value)

        db.commit()

        db.refresh(product_images_edited_record)

        product_images_edited_record = (
            product_images_edited_record.to_dict()
            if hasattr(product_images_edited_record, "to_dict")
            else vars(product_images_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_images_edited_record": product_images_edited_record},
    }
    return res


async def put_promo_codes_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPromoCodesId,
):
    id: str = raw_data.id
    code: str = raw_data.code
    discount_type: str = raw_data.discount_type
    discount_value: float = raw_data.discount_value
    is_active: Union[int, float] = raw_data.is_active
    expires_at_dt: str = convert_to_datetime(raw_data.expires_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.PromoCodes)
    query = query.filter(and_(models.PromoCodes.id == id))
    promo_codes_edited_record = query.first()

    if promo_codes_edited_record:
        for key, value in {
            "id": id,
            "code": code,
            "is_active": is_active,
            "created_at_dt": created_at_dt,
            "discount_type": discount_type,
            "expires_at_dt": expires_at_dt,
            "discount_value": discount_value,
        }.items():
            setattr(promo_codes_edited_record, key, value)

        db.commit()

        db.refresh(promo_codes_edited_record)

        promo_codes_edited_record = (
            promo_codes_edited_record.to_dict()
            if hasattr(promo_codes_edited_record, "to_dict")
            else vars(promo_codes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"promo_codes_edited_record": promo_codes_edited_record},
    }
    return res


async def post_products(
    request: Request,
    db: Session,
    raw_data: schemas.PostProducts,
):
    name: str = raw_data.name
    slug: str = raw_data.slug
    description: str = raw_data.description
    ingredients: str = raw_data.ingredients
    price: float = raw_data.price
    compare_price: float = raw_data.compare_price
    category: str = raw_data.category
    is_bestseller: Union[int, float] = raw_data.is_bestseller
    is_new: Union[int, float] = raw_data.is_new
    average_rating: float = raw_data.average_rating
    review_count: Union[int, float] = raw_data.review_count
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "name": name,
        "slug": slug,
        "price": price,
        "is_new": is_new,
        "category": category,
        "description": description,
        "ingredients": ingredients,
        "review_count": review_count,
        "compare_price": compare_price,
        "created_at_dt": created_at_dt,
        "is_bestseller": is_bestseller,
        "updated_at_dt": updated_at_dt,
        "average_rating": average_rating,
    }
    new_products = models.Products(**record_to_be_added)
    db.add(new_products)
    db.commit()
    db.refresh(new_products)
    products_inserted_record = new_products.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_inserted_record": products_inserted_record},
    }
    return res


async def get_order_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.id == id))

    order_items_one = query.first()

    order_items_one = (
        (
            order_items_one.to_dict()
            if hasattr(order_items_one, "to_dict")
            else vars(order_items_one)
        )
        if order_items_one
        else order_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_one": order_items_one},
    }
    return res


async def put_purchase_orders_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPurchaseOrdersId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    status: str = raw_data.status
    subtotal: float = raw_data.subtotal
    discount_amount: float = raw_data.discount_amount
    shipping_cost: float = raw_data.shipping_cost
    total: float = raw_data.total
    shipping_address_text: str = raw_data.shipping_address_text
    tracking_number: str = raw_data.tracking_number
    promo_code_id: Union[int, float] = raw_data.promo_code_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.PurchaseOrders)
    query = query.filter(and_(models.PurchaseOrders.id == id))
    purchase_orders_edited_record = query.first()

    if purchase_orders_edited_record:
        for key, value in {
            "id": id,
            "total": total,
            "status": status,
            "user_id": user_id,
            "subtotal": subtotal,
            "created_at_dt": created_at_dt,
            "promo_code_id": promo_code_id,
            "shipping_cost": shipping_cost,
            "updated_at_dt": updated_at_dt,
            "discount_amount": discount_amount,
            "tracking_number": tracking_number,
            "shipping_address_text": shipping_address_text,
        }.items():
            setattr(purchase_orders_edited_record, key, value)

        db.commit()

        db.refresh(purchase_orders_edited_record)

        purchase_orders_edited_record = (
            purchase_orders_edited_record.to_dict()
            if hasattr(purchase_orders_edited_record, "to_dict")
            else vars(purchase_orders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"purchase_orders_edited_record": purchase_orders_edited_record},
    }
    return res


async def get_product_images(
    request: Request,
    db: Session,
):

    query = db.query(models.ProductImages)

    product_images_all = query.all()
    product_images_all = (
        [new_data.to_dict() for new_data in product_images_all]
        if product_images_all
        else product_images_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_images_all": product_images_all},
    }
    return res


async def post_product_shades(
    request: Request,
    db: Session,
    raw_data: schemas.PostProductShades,
):
    product_id: Union[int, float] = raw_data.product_id
    shade_name: str = raw_data.shade_name
    hex_code: str = raw_data.hex_code
    image_url: str = raw_data.image_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "hex_code": hex_code,
        "image_url": image_url,
        "product_id": product_id,
        "shade_name": shade_name,
        "created_at_dt": created_at_dt,
    }
    new_product_shades = models.ProductShades(**record_to_be_added)
    db.add(new_product_shades)
    db.commit()
    db.refresh(new_product_shades)
    product_shades_inserted_record = new_product_shades.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_shades_inserted_record": product_shades_inserted_record},
    }
    return res


async def get_user_profiles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserProfiles)
    query = query.filter(and_(models.UserProfiles.id == id))

    user_profiles_one = query.first()

    user_profiles_one = (
        (
            user_profiles_one.to_dict()
            if hasattr(user_profiles_one, "to_dict")
            else vars(user_profiles_one)
        )
        if user_profiles_one
        else user_profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_one": user_profiles_one},
    }
    return res


async def put_wishlists_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutWishlistsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    product_id: Union[int, float] = raw_data.product_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Wishlists)
    query = query.filter(and_(models.Wishlists.id == id))
    wishlists_edited_record = query.first()

    if wishlists_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "product_id": product_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(wishlists_edited_record, key, value)

        db.commit()

        db.refresh(wishlists_edited_record)

        wishlists_edited_record = (
            wishlists_edited_record.to_dict()
            if hasattr(wishlists_edited_record, "to_dict")
            else vars(wishlists_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wishlists_edited_record": wishlists_edited_record},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(
    request: Request,
    db: Session,
):

    # get auth header

    try:
        auth_header = request.headers.get("authorization")
        auth_header = (
            auth_header[7:]
            if auth_header and auth_header.lower().startswith("bearer ")
            else auth_header
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """lY7jFBGWpIyUa-u4SzDDYGuUSBfMuOCGER8lnrmJ-do=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res


async def get_editorial_products_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.EditorialProducts)
    query = query.filter(and_(models.EditorialProducts.id == id))

    editorial_products_one = query.first()

    editorial_products_one = (
        (
            editorial_products_one.to_dict()
            if hasattr(editorial_products_one, "to_dict")
            else vars(editorial_products_one)
        )
        if editorial_products_one
        else editorial_products_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"editorial_products_one": editorial_products_one},
    }
    return res


async def post_editorial_articles(
    request: Request,
    db: Session,
    raw_data: schemas.PostEditorialArticles,
):
    title: str = raw_data.title
    slug: str = raw_data.slug
    article_type: str = raw_data.article_type
    hero_image_url: str = raw_data.hero_image_url
    body_content: str = raw_data.body_content
    author_name: str = raw_data.author_name
    published_at_dt: str = convert_to_datetime(raw_data.published_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "slug": slug,
        "title": title,
        "author_name": author_name,
        "article_type": article_type,
        "body_content": body_content,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "hero_image_url": hero_image_url,
        "published_at_dt": published_at_dt,
    }
    new_editorial_articles = models.EditorialArticles(**record_to_be_added)
    db.add(new_editorial_articles)
    db.commit()
    db.refresh(new_editorial_articles)
    editorial_articles_inserted_record = new_editorial_articles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "editorial_articles_inserted_record": editorial_articles_inserted_record
        },
    }
    return res


async def put_cart_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCartItemsId,
):
    id: str = raw_data.id
    cart_id: Union[int, float] = raw_data.cart_id
    product_id: Union[int, float] = raw_data.product_id
    shade_id: Union[int, float] = raw_data.shade_id
    quantity: Union[int, float] = raw_data.quantity
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.CartItems)
    query = query.filter(and_(models.CartItems.id == id))
    cart_items_edited_record = query.first()

    if cart_items_edited_record:
        for key, value in {
            "id": id,
            "cart_id": cart_id,
            "quantity": quantity,
            "shade_id": shade_id,
            "product_id": product_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(cart_items_edited_record, key, value)

        db.commit()

        db.refresh(cart_items_edited_record)

        cart_items_edited_record = (
            cart_items_edited_record.to_dict()
            if hasattr(cart_items_edited_record, "to_dict")
            else vars(cart_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cart_items_edited_record": cart_items_edited_record},
    }
    return res


async def delete_user_addresses_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserAddresses)
    query = query.filter(and_(models.UserAddresses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_addresses_deleted = record_to_delete.to_dict()
    else:
        user_addresses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_addresses_deleted": user_addresses_deleted},
    }
    return res


async def delete_promo_codes_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PromoCodes)
    query = query.filter(and_(models.PromoCodes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        promo_codes_deleted = record_to_delete.to_dict()
    else:
        promo_codes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"promo_codes_deleted": promo_codes_deleted},
    }
    return res


async def put_product_shades_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProductShadesId,
):
    id: str = raw_data.id
    product_id: Union[int, float] = raw_data.product_id
    shade_name: str = raw_data.shade_name
    hex_code: str = raw_data.hex_code
    image_url: str = raw_data.image_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ProductShades)
    query = query.filter(and_(models.ProductShades.id == id))
    product_shades_edited_record = query.first()

    if product_shades_edited_record:
        for key, value in {
            "id": id,
            "hex_code": hex_code,
            "image_url": image_url,
            "product_id": product_id,
            "shade_name": shade_name,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(product_shades_edited_record, key, value)

        db.commit()

        db.refresh(product_shades_edited_record)

        product_shades_edited_record = (
            product_shades_edited_record.to_dict()
            if hasattr(product_shades_edited_record, "to_dict")
            else vars(product_shades_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_shades_edited_record": product_shades_edited_record},
    }
    return res


async def post_user_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostUserProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    skin_tone: str = raw_data.skin_tone
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "last_name": last_name,
        "skin_tone": skin_tone,
        "first_name": first_name,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
    }
    new_user_profiles = models.UserProfiles(**record_to_be_added)
    db.add(new_user_profiles)
    db.commit()
    db.refresh(new_user_profiles)
    user_profiles_inserted_record = new_user_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_inserted_record": user_profiles_inserted_record},
    }
    return res


async def delete_wishlists_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Wishlists)
    query = query.filter(and_(models.Wishlists.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        wishlists_deleted = record_to_delete.to_dict()
    else:
        wishlists_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wishlists_deleted": wishlists_deleted},
    }
    return res


async def post_order_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostOrderItems,
):
    order_id: Union[int, float] = raw_data.order_id
    product_id: Union[int, float] = raw_data.product_id
    shade_id: Union[int, float] = raw_data.shade_id
    quantity: Union[int, float] = raw_data.quantity
    unit_price: float = raw_data.unit_price
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "order_id": order_id,
        "quantity": quantity,
        "shade_id": shade_id,
        "product_id": product_id,
        "unit_price": unit_price,
        "created_at_dt": created_at_dt,
    }
    new_order_items = models.OrderItems(**record_to_be_added)
    db.add(new_order_items)
    db.commit()
    db.refresh(new_order_items)
    order_items_inserted_record = new_order_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_inserted_record": order_items_inserted_record},
    }
    return res


async def delete_cart_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CartItems)
    query = query.filter(and_(models.CartItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        cart_items_deleted = record_to_delete.to_dict()
    else:
        cart_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cart_items_deleted": cart_items_deleted},
    }
    return res


async def delete_user_profiles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserProfiles)
    query = query.filter(and_(models.UserProfiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_profiles_deleted = record_to_delete.to_dict()
    else:
        user_profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_deleted": user_profiles_deleted},
    }
    return res


async def put_editorial_articles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutEditorialArticlesId,
):
    id: str = raw_data.id
    title: str = raw_data.title
    slug: str = raw_data.slug
    article_type: str = raw_data.article_type
    hero_image_url: str = raw_data.hero_image_url
    body_content: str = raw_data.body_content
    author_name: str = raw_data.author_name
    published_at_dt: str = convert_to_datetime(raw_data.published_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.EditorialArticles)
    query = query.filter(and_(models.EditorialArticles.id == id))
    editorial_articles_edited_record = query.first()

    if editorial_articles_edited_record:
        for key, value in {
            "id": id,
            "slug": slug,
            "title": title,
            "author_name": author_name,
            "article_type": article_type,
            "body_content": body_content,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "hero_image_url": hero_image_url,
            "published_at_dt": published_at_dt,
        }.items():
            setattr(editorial_articles_edited_record, key, value)

        db.commit()

        db.refresh(editorial_articles_edited_record)

        editorial_articles_edited_record = (
            editorial_articles_edited_record.to_dict()
            if hasattr(editorial_articles_edited_record, "to_dict")
            else vars(editorial_articles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"editorial_articles_edited_record": editorial_articles_edited_record},
    }
    return res


async def get_product_images_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ProductImages)
    query = query.filter(and_(models.ProductImages.id == id))

    product_images_one = query.first()

    product_images_one = (
        (
            product_images_one.to_dict()
            if hasattr(product_images_one, "to_dict")
            else vars(product_images_one)
        )
        if product_images_one
        else product_images_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_images_one": product_images_one},
    }
    return res


async def delete_purchase_orders_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PurchaseOrders)
    query = query.filter(and_(models.PurchaseOrders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        purchase_orders_deleted = record_to_delete.to_dict()
    else:
        purchase_orders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"purchase_orders_deleted": purchase_orders_deleted},
    }
    return res


async def put_order_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutOrderItemsId,
):
    id: str = raw_data.id
    order_id: Union[int, float] = raw_data.order_id
    product_id: Union[int, float] = raw_data.product_id
    shade_id: Union[int, float] = raw_data.shade_id
    quantity: Union[int, float] = raw_data.quantity
    unit_price: float = raw_data.unit_price
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.id == id))
    order_items_edited_record = query.first()

    if order_items_edited_record:
        for key, value in {
            "id": id,
            "order_id": order_id,
            "quantity": quantity,
            "shade_id": shade_id,
            "product_id": product_id,
            "unit_price": unit_price,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(order_items_edited_record, key, value)

        db.commit()

        db.refresh(order_items_edited_record)

        order_items_edited_record = (
            order_items_edited_record.to_dict()
            if hasattr(order_items_edited_record, "to_dict")
            else vars(order_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_edited_record": order_items_edited_record},
    }
    return res


async def get_cart_items(
    request: Request,
    db: Session,
):

    query = db.query(models.CartItems)

    cart_items_all = query.all()
    cart_items_all = (
        [new_data.to_dict() for new_data in cart_items_all]
        if cart_items_all
        else cart_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cart_items_all": cart_items_all},
    }
    return res


async def get_users(
    request: Request,
    db: Session,
):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: str = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_carts(
    request: Request,
    db: Session,
):

    query = db.query(models.Carts)

    carts_all = query.all()
    carts_all = (
        [new_data.to_dict() for new_data in carts_all] if carts_all else carts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"carts_all": carts_all},
    }
    return res


async def get_carts_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Carts)
    query = query.filter(and_(models.Carts.id == id))

    carts_one = query.first()

    carts_one = (
        (carts_one.to_dict() if hasattr(carts_one, "to_dict") else vars(carts_one))
        if carts_one
        else carts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"carts_one": carts_one},
    }
    return res


async def delete_order_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        order_items_deleted = record_to_delete.to_dict()
    else:
        order_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_deleted": order_items_deleted},
    }
    return res


async def delete_product_shades_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ProductShades)
    query = query.filter(and_(models.ProductShades.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        product_shades_deleted = record_to_delete.to_dict()
    else:
        product_shades_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_shades_deleted": product_shades_deleted},
    }
    return res


async def post_product_images(
    request: Request,
    db: Session,
    raw_data: schemas.PostProductImages,
):
    product_id: Union[int, float] = raw_data.product_id
    image_url: str = raw_data.image_url
    alt_text: str = raw_data.alt_text
    sort_order: Union[int, float] = raw_data.sort_order
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "alt_text": alt_text,
        "image_url": image_url,
        "product_id": product_id,
        "sort_order": sort_order,
        "created_at_dt": created_at_dt,
    }
    new_product_images = models.ProductImages(**record_to_be_added)
    db.add(new_product_images)
    db.commit()
    db.refresh(new_product_images)
    product_images_inserted_record = new_product_images.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_images_inserted_record": product_images_inserted_record},
    }
    return res


async def put_user_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUserProfilesId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    skin_tone: str = raw_data.skin_tone
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.UserProfiles)
    query = query.filter(and_(models.UserProfiles.id == id))
    user_profiles_edited_record = query.first()

    if user_profiles_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "last_name": last_name,
            "skin_tone": skin_tone,
            "first_name": first_name,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
        }.items():
            setattr(user_profiles_edited_record, key, value)

        db.commit()

        db.refresh(user_profiles_edited_record)

        user_profiles_edited_record = (
            user_profiles_edited_record.to_dict()
            if hasattr(user_profiles_edited_record, "to_dict")
            else vars(user_profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_edited_record": user_profiles_edited_record},
    }
    return res


async def post_carts(
    request: Request,
    db: Session,
    raw_data: schemas.PostCarts,
):
    user_id: Union[int, float] = raw_data.user_id
    session_id: str = raw_data.session_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "session_id": session_id,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
    }
    new_carts = models.Carts(**record_to_be_added)
    db.add(new_carts)
    db.commit()
    db.refresh(new_carts)
    carts_inserted_record = new_carts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"carts_inserted_record": carts_inserted_record},
    }
    return res


async def put_carts_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCartsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    session_id: str = raw_data.session_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Carts)
    query = query.filter(and_(models.Carts.id == id))
    carts_edited_record = query.first()

    if carts_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "session_id": session_id,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
        }.items():
            setattr(carts_edited_record, key, value)

        db.commit()

        db.refresh(carts_edited_record)

        carts_edited_record = (
            carts_edited_record.to_dict()
            if hasattr(carts_edited_record, "to_dict")
            else vars(carts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"carts_edited_record": carts_edited_record},
    }
    return res


async def delete_carts_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Carts)
    query = query.filter(and_(models.Carts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        carts_deleted = record_to_delete.to_dict()
    else:
        carts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"carts_deleted": carts_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request,
    db: Session,
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """lY7jFBGWpIyUa-u4SzDDYGuUSBfMuOCGER8lnrmJ-do="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_user_addresses(
    request: Request,
    db: Session,
):

    query = db.query(models.UserAddresses)

    user_addresses_all = query.all()
    user_addresses_all = (
        [new_data.to_dict() for new_data in user_addresses_all]
        if user_addresses_all
        else user_addresses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_addresses_all": user_addresses_all},
    }
    return res


async def get_user_addresses_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserAddresses)
    query = query.filter(and_(models.UserAddresses.id == id))

    user_addresses_one = query.first()

    user_addresses_one = (
        (
            user_addresses_one.to_dict()
            if hasattr(user_addresses_one, "to_dict")
            else vars(user_addresses_one)
        )
        if user_addresses_one
        else user_addresses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_addresses_one": user_addresses_one},
    }
    return res


async def post_user_addresses(
    request: Request,
    db: Session,
    raw_data: schemas.PostUserAddresses,
):
    user_id: Union[int, float] = raw_data.user_id
    address_line1: str = raw_data.address_line1
    address_line2: str = raw_data.address_line2
    city: str = raw_data.city
    state: str = raw_data.state
    postal_code: str = raw_data.postal_code
    country: str = raw_data.country
    is_default: Union[int, float] = raw_data.is_default
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "city": city,
        "state": state,
        "country": country,
        "user_id": user_id,
        "is_default": is_default,
        "postal_code": postal_code,
        "address_line1": address_line1,
        "address_line2": address_line2,
        "created_at_dt": created_at_dt,
    }
    new_user_addresses = models.UserAddresses(**record_to_be_added)
    db.add(new_user_addresses)
    db.commit()
    db.refresh(new_user_addresses)
    user_addresses_inserted_record = new_user_addresses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_addresses_inserted_record": user_addresses_inserted_record},
    }
    return res


async def put_user_addresses_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUserAddressesId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    address_line1: str = raw_data.address_line1
    address_line2: str = raw_data.address_line2
    city: str = raw_data.city
    state: str = raw_data.state
    postal_code: str = raw_data.postal_code
    country: str = raw_data.country
    is_default: Union[int, float] = raw_data.is_default
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.UserAddresses)
    query = query.filter(and_(models.UserAddresses.id == id))
    user_addresses_edited_record = query.first()

    if user_addresses_edited_record:
        for key, value in {
            "id": id,
            "city": city,
            "state": state,
            "country": country,
            "user_id": user_id,
            "is_default": is_default,
            "postal_code": postal_code,
            "address_line1": address_line1,
            "address_line2": address_line2,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(user_addresses_edited_record, key, value)

        db.commit()

        db.refresh(user_addresses_edited_record)

        user_addresses_edited_record = (
            user_addresses_edited_record.to_dict()
            if hasattr(user_addresses_edited_record, "to_dict")
            else vars(user_addresses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_addresses_edited_record": user_addresses_edited_record},
    }
    return res


async def get_products(
    request: Request,
    db: Session,
):

    query = db.query(models.Products)

    products_all = query.all()
    products_all = (
        [new_data.to_dict() for new_data in products_all]
        if products_all
        else products_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_all": products_all},
    }
    return res


async def get_promo_codes(
    request: Request,
    db: Session,
):

    query = db.query(models.PromoCodes)

    promo_codes_all = query.all()
    promo_codes_all = (
        [new_data.to_dict() for new_data in promo_codes_all]
        if promo_codes_all
        else promo_codes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"promo_codes_all": promo_codes_all},
    }
    return res


async def get_reviews(
    request: Request,
    db: Session,
):

    query = db.query(models.Reviews)

    reviews_all = query.all()
    reviews_all = (
        [new_data.to_dict() for new_data in reviews_all] if reviews_all else reviews_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_all": reviews_all},
    }
    return res


async def get_wishlists(
    request: Request,
    db: Session,
):

    query = db.query(models.Wishlists)

    wishlists_all = query.all()
    wishlists_all = (
        [new_data.to_dict() for new_data in wishlists_all]
        if wishlists_all
        else wishlists_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wishlists_all": wishlists_all},
    }
    return res


async def get_promo_codes_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PromoCodes)
    query = query.filter(and_(models.PromoCodes.id == id))

    promo_codes_one = query.first()

    promo_codes_one = (
        (
            promo_codes_one.to_dict()
            if hasattr(promo_codes_one, "to_dict")
            else vars(promo_codes_one)
        )
        if promo_codes_one
        else promo_codes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"promo_codes_one": promo_codes_one},
    }
    return res


async def post_promo_codes(
    request: Request,
    db: Session,
    raw_data: schemas.PostPromoCodes,
):
    code: str = raw_data.code
    discount_type: str = raw_data.discount_type
    discount_value: float = raw_data.discount_value
    is_active: Union[int, float] = raw_data.is_active
    expires_at_dt: str = convert_to_datetime(raw_data.expires_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "code": code,
        "is_active": is_active,
        "created_at_dt": created_at_dt,
        "discount_type": discount_type,
        "expires_at_dt": expires_at_dt,
        "discount_value": discount_value,
    }
    new_promo_codes = models.PromoCodes(**record_to_be_added)
    db.add(new_promo_codes)
    db.commit()
    db.refresh(new_promo_codes)
    promo_codes_inserted_record = new_promo_codes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"promo_codes_inserted_record": promo_codes_inserted_record},
    }
    return res


async def get_reviews_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))

    reviews_one = query.first()

    reviews_one = (
        (
            reviews_one.to_dict()
            if hasattr(reviews_one, "to_dict")
            else vars(reviews_one)
        )
        if reviews_one
        else reviews_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_one": reviews_one},
    }
    return res


async def get_purchase_orders(
    request: Request,
    db: Session,
):

    query = db.query(models.PurchaseOrders)

    purchase_orders_all = query.all()
    purchase_orders_all = (
        [new_data.to_dict() for new_data in purchase_orders_all]
        if purchase_orders_all
        else purchase_orders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"purchase_orders_all": purchase_orders_all},
    }
    return res


async def get_purchase_orders_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PurchaseOrders)
    query = query.filter(and_(models.PurchaseOrders.id == id))

    purchase_orders_one = query.first()

    purchase_orders_one = (
        (
            purchase_orders_one.to_dict()
            if hasattr(purchase_orders_one, "to_dict")
            else vars(purchase_orders_one)
        )
        if purchase_orders_one
        else purchase_orders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"purchase_orders_one": purchase_orders_one},
    }
    return res


async def post_purchase_orders(
    request: Request,
    db: Session,
    raw_data: schemas.PostPurchaseOrders,
):
    user_id: Union[int, float] = raw_data.user_id
    status: str = raw_data.status
    subtotal: float = raw_data.subtotal
    discount_amount: float = raw_data.discount_amount
    shipping_cost: float = raw_data.shipping_cost
    total: float = raw_data.total
    shipping_address_text: str = raw_data.shipping_address_text
    tracking_number: str = raw_data.tracking_number
    promo_code_id: Union[int, float] = raw_data.promo_code_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "total": total,
        "status": status,
        "user_id": user_id,
        "subtotal": subtotal,
        "created_at_dt": created_at_dt,
        "promo_code_id": promo_code_id,
        "shipping_cost": shipping_cost,
        "updated_at_dt": updated_at_dt,
        "discount_amount": discount_amount,
        "tracking_number": tracking_number,
        "shipping_address_text": shipping_address_text,
    }
    new_purchase_orders = models.PurchaseOrders(**record_to_be_added)
    db.add(new_purchase_orders)
    db.commit()
    db.refresh(new_purchase_orders)
    purchase_orders_inserted_record = new_purchase_orders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"purchase_orders_inserted_record": purchase_orders_inserted_record},
    }
    return res


async def get_editorial_articles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.EditorialArticles)
    query = query.filter(and_(models.EditorialArticles.id == id))

    editorial_articles_one = query.first()

    editorial_articles_one = (
        (
            editorial_articles_one.to_dict()
            if hasattr(editorial_articles_one, "to_dict")
            else vars(editorial_articles_one)
        )
        if editorial_articles_one
        else editorial_articles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"editorial_articles_one": editorial_articles_one},
    }
    return res


async def get_cart_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CartItems)
    query = query.filter(and_(models.CartItems.id == id))

    cart_items_one = query.first()

    cart_items_one = (
        (
            cart_items_one.to_dict()
            if hasattr(cart_items_one, "to_dict")
            else vars(cart_items_one)
        )
        if cart_items_one
        else cart_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cart_items_one": cart_items_one},
    }
    return res


async def get_order_items(
    request: Request,
    db: Session,
):

    query = db.query(models.OrderItems)

    order_items_all = query.all()
    order_items_all = (
        [new_data.to_dict() for new_data in order_items_all]
        if order_items_all
        else order_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_all": order_items_all},
    }
    return res


async def get_wishlists_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Wishlists)
    query = query.filter(and_(models.Wishlists.id == id))

    wishlists_one = query.first()

    wishlists_one = (
        (
            wishlists_one.to_dict()
            if hasattr(wishlists_one, "to_dict")
            else vars(wishlists_one)
        )
        if wishlists_one
        else wishlists_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wishlists_one": wishlists_one},
    }
    return res


async def get_products_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))

    products_one = query.first()

    products_one = (
        (
            products_one.to_dict()
            if hasattr(products_one, "to_dict")
            else vars(products_one)
        )
        if products_one
        else products_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_one": products_one},
    }
    return res


async def post_cart_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostCartItems,
):
    cart_id: Union[int, float] = raw_data.cart_id
    product_id: Union[int, float] = raw_data.product_id
    shade_id: Union[int, float] = raw_data.shade_id
    quantity: Union[int, float] = raw_data.quantity
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "cart_id": cart_id,
        "quantity": quantity,
        "shade_id": shade_id,
        "product_id": product_id,
        "created_at_dt": created_at_dt,
    }
    new_cart_items = models.CartItems(**record_to_be_added)
    db.add(new_cart_items)
    db.commit()
    db.refresh(new_cart_items)
    cart_items_inserted_record = new_cart_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cart_items_inserted_record": cart_items_inserted_record},
    }
    return res


async def post_wishlists(
    request: Request,
    db: Session,
    raw_data: schemas.PostWishlists,
):
    user_id: Union[int, float] = raw_data.user_id
    product_id: Union[int, float] = raw_data.product_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "product_id": product_id,
        "created_at_dt": created_at_dt,
    }
    new_wishlists = models.Wishlists(**record_to_be_added)
    db.add(new_wishlists)
    db.commit()
    db.refresh(new_wishlists)
    wishlists_inserted_record = new_wishlists.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wishlists_inserted_record": wishlists_inserted_record},
    }
    return res


async def post_reviews(
    request: Request,
    db: Session,
    raw_data: schemas.PostReviews,
):
    user_id: Union[int, float] = raw_data.user_id
    product_id: Union[int, float] = raw_data.product_id
    order_id: Union[int, float] = raw_data.order_id
    rating: Union[int, float] = raw_data.rating
    title: str = raw_data.title
    comment: str = raw_data.comment
    is_verified_purchase: Union[int, float] = raw_data.is_verified_purchase
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "title": title,
        "rating": rating,
        "comment": comment,
        "user_id": user_id,
        "order_id": order_id,
        "product_id": product_id,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "is_verified_purchase": is_verified_purchase,
    }
    new_reviews = models.Reviews(**record_to_be_added)
    db.add(new_reviews)
    db.commit()
    db.refresh(new_reviews)
    reviews_inserted_record = new_reviews.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_inserted_record": reviews_inserted_record},
    }
    return res


async def put_reviews_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutReviewsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    product_id: Union[int, float] = raw_data.product_id
    order_id: Union[int, float] = raw_data.order_id
    rating: Union[int, float] = raw_data.rating
    title: str = raw_data.title
    comment: str = raw_data.comment
    is_verified_purchase: Union[int, float] = raw_data.is_verified_purchase
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))
    reviews_edited_record = query.first()

    if reviews_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "rating": rating,
            "comment": comment,
            "user_id": user_id,
            "order_id": order_id,
            "product_id": product_id,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "is_verified_purchase": is_verified_purchase,
        }.items():
            setattr(reviews_edited_record, key, value)

        db.commit()

        db.refresh(reviews_edited_record)

        reviews_edited_record = (
            reviews_edited_record.to_dict()
            if hasattr(reviews_edited_record, "to_dict")
            else vars(reviews_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_edited_record": reviews_edited_record},
    }
    return res


async def get_editorial_products(
    request: Request,
    db: Session,
):

    query = db.query(models.EditorialProducts)

    editorial_products_all = query.all()
    editorial_products_all = (
        [new_data.to_dict() for new_data in editorial_products_all]
        if editorial_products_all
        else editorial_products_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"editorial_products_all": editorial_products_all},
    }
    return res


async def get_product_shades(
    request: Request,
    db: Session,
):

    query = db.query(models.ProductShades)

    product_shades_all = query.all()
    product_shades_all = (
        [new_data.to_dict() for new_data in product_shades_all]
        if product_shades_all
        else product_shades_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_shades_all": product_shades_all},
    }
    return res


async def delete_reviews_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reviews_deleted = record_to_delete.to_dict()
    else:
        reviews_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_deleted": reviews_deleted},
    }
    return res


async def get_editorial_articles(
    request: Request,
    db: Session,
):

    query = db.query(models.EditorialArticles)

    editorial_articles_all = query.all()
    editorial_articles_all = (
        [new_data.to_dict() for new_data in editorial_articles_all]
        if editorial_articles_all
        else editorial_articles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"editorial_articles_all": editorial_articles_all},
    }
    return res


async def get_user_profiles(
    request: Request,
    db: Session,
):

    query = db.query(models.UserProfiles)

    user_profiles_all = query.all()
    user_profiles_all = (
        [new_data.to_dict() for new_data in user_profiles_all]
        if user_profiles_all
        else user_profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_all": user_profiles_all},
    }
    return res


async def post_editorial_products(
    request: Request,
    db: Session,
    raw_data: schemas.PostEditorialProducts,
):
    article_id: Union[int, float] = raw_data.article_id
    product_id: Union[int, float] = raw_data.product_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "article_id": article_id,
        "product_id": product_id,
        "created_at_dt": created_at_dt,
    }
    new_editorial_products = models.EditorialProducts(**record_to_be_added)
    db.add(new_editorial_products)
    db.commit()
    db.refresh(new_editorial_products)
    editorial_products_inserted_record = new_editorial_products.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "editorial_products_inserted_record": editorial_products_inserted_record
        },
    }
    return res


async def put_editorial_products_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutEditorialProductsId,
):
    id: str = raw_data.id
    article_id: Union[int, float] = raw_data.article_id
    product_id: Union[int, float] = raw_data.product_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.EditorialProducts)
    query = query.filter(and_(models.EditorialProducts.id == id))
    editorial_products_edited_record = query.first()

    if editorial_products_edited_record:
        for key, value in {
            "id": id,
            "article_id": article_id,
            "product_id": product_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(editorial_products_edited_record, key, value)

        db.commit()

        db.refresh(editorial_products_edited_record)

        editorial_products_edited_record = (
            editorial_products_edited_record.to_dict()
            if hasattr(editorial_products_edited_record, "to_dict")
            else vars(editorial_products_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"editorial_products_edited_record": editorial_products_edited_record},
    }
    return res


async def delete_editorial_products_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.EditorialProducts)
    query = query.filter(and_(models.EditorialProducts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        editorial_products_deleted = record_to_delete.to_dict()
    else:
        editorial_products_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"editorial_products_deleted": editorial_products_deleted},
    }
    return res


async def put_products_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProductsId,
):
    id: str = raw_data.id
    name: str = raw_data.name
    slug: str = raw_data.slug
    description: str = raw_data.description
    ingredients: str = raw_data.ingredients
    price: float = raw_data.price
    compare_price: float = raw_data.compare_price
    category: str = raw_data.category
    is_bestseller: Union[int, float] = raw_data.is_bestseller
    is_new: Union[int, float] = raw_data.is_new
    average_rating: float = raw_data.average_rating
    review_count: Union[int, float] = raw_data.review_count
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))
    products_edited_record = query.first()

    if products_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "slug": slug,
            "price": price,
            "is_new": is_new,
            "category": category,
            "description": description,
            "ingredients": ingredients,
            "review_count": review_count,
            "compare_price": compare_price,
            "created_at_dt": created_at_dt,
            "is_bestseller": is_bestseller,
            "updated_at_dt": updated_at_dt,
            "average_rating": average_rating,
        }.items():
            setattr(products_edited_record, key, value)

        db.commit()

        db.refresh(products_edited_record)

        products_edited_record = (
            products_edited_record.to_dict()
            if hasattr(products_edited_record, "to_dict")
            else vars(products_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_edited_record": products_edited_record},
    }
    return res


async def delete_products_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        products_deleted = record_to_delete.to_dict()
    else:
        products_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_deleted": products_deleted},
    }
    return res


async def delete_editorial_articles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.EditorialArticles)
    query = query.filter(and_(models.EditorialArticles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        editorial_articles_deleted = record_to_delete.to_dict()
    else:
        editorial_articles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"editorial_articles_deleted": editorial_articles_deleted},
    }
    return res


async def delete_product_images_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ProductImages)
    query = query.filter(and_(models.ProductImages.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        product_images_deleted = record_to_delete.to_dict()
    else:
        product_images_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_images_deleted": product_images_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
