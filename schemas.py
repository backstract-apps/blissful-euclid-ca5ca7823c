from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    goal_calories: Optional[Union[int, float]]=None
    weight_kg: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    goal_calories: Optional[Union[int, float]]=None
    weight_kg: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class FoodItems(BaseModel):
    name: Optional[str]=None
    protein_g: Optional[float]=None
    fat_g: Optional[float]=None
    carbs_g: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadFoodItems(BaseModel):
    name: Optional[str]=None
    protein_g: Optional[float]=None
    fat_g: Optional[float]=None
    carbs_g: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    total_servings: Optional[Union[int, float]]=None
    ingredients_json: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadRecipes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    total_servings: Optional[Union[int, float]]=None
    ingredients_json: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MealLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    log_date_dt: Optional[Any]=None
    meal_type: Optional[str]=None
    food_item_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    quantity_g: Optional[float]=None


class ReadMealLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    log_date_dt: Optional[Any]=None
    meal_type: Optional[str]=None
    food_item_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    quantity_g: Optional[float]=None
    class Config:
        from_attributes = True


class UserMetrics(BaseModel):
    user_id: Optional[Union[int, float]]=None
    logged_date_dt: Optional[datetime.date]=None
    weight_kg: Optional[float]=None
    activity_level: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUserMetrics(BaseModel):
    user_id: Optional[Union[int, float]]=None
    logged_date_dt: Optional[datetime.date]=None
    weight_kg: Optional[float]=None
    activity_level: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    goal_calories: Optional[Any]=None
    weight_kg: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserMetrics(BaseModel):
    user_id: Optional[Any]=None
    logged_date_dt: Optional[Any]=None
    weight_kg: Optional[Any]=None
    activity_level: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMealLogsId(BaseModel):
    id: Any = Field(...)
    user_id: Optional[Any]=None
    log_date_dt: Optional[str]=None
    meal_type: Optional[str]=None
    food_item_id: Optional[Any]=None
    recipe_id: Optional[Any]=None
    quantity_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PostRecipes(BaseModel):
    user_id: Optional[Any]=None
    name: Optional[str]=None
    total_servings: Optional[Any]=None
    ingredients_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFoodItems(BaseModel):
    name: Optional[str]=None
    protein_g: Optional[Any]=None
    fat_g: Optional[Any]=None
    carbs_g: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserMetricsId(BaseModel):
    id: Any = Field(...)
    user_id: Optional[Any]=None
    logged_date_dt: Optional[Any]=None
    weight_kg: Optional[Any]=None
    activity_level: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Any = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    goal_calories: Optional[Any]=None
    weight_kg: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMealLogs(BaseModel):
    user_id: Optional[Any]=None
    log_date_dt: Optional[str]=None
    meal_type: Optional[str]=None
    food_item_id: Optional[Any]=None
    recipe_id: Optional[Any]=None
    quantity_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PutRecipesId(BaseModel):
    id: Any = Field(...)
    user_id: Optional[Any]=None
    name: Optional[str]=None
    total_servings: Optional[Any]=None
    ingredients_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutFoodItemsId(BaseModel):
    id: Any = Field(...)
    name: Optional[str]=None
    protein_g: Optional[Any]=None
    fat_g: Optional[Any]=None
    carbs_g: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteUserMetricsIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_metrics_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMealLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipesIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserMetricsIdQueryParams(BaseModel):
    """Query parameter validation for get_user_metrics_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
