from fastapi import APIRouter
from pydantic import BaseModel
from app.common.system_settings import get_system_settings, get_setting, update_setting
from app.common.serialization import dataframe_to_records

router = APIRouter(prefix="/settings", tags=["settings"])


class SettingUpdate(BaseModel):
    setting_value: str


@router.get("/")
def settings():
    df = get_system_settings()

    return {
        "records": dataframe_to_records(df)
    }


@router.get("/{setting_key}")
def setting_detail(setting_key: str):
    value = get_setting(setting_key, "")

    return {
        "setting_key": setting_key,
        "setting_value": value
    }


@router.put("/{setting_key}")
def setting_update(setting_key: str, payload: SettingUpdate):
    update_setting(setting_key, payload.setting_value)

    return {
        "setting_key": setting_key,
        "setting_value": payload.setting_value,
        "status": "updated"
    }
