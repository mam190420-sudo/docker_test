from fastapi import APIRouter
from app.api import chat,auth

router =APIRouter()
router.include_router(
    auth.router_auth
)
router.include_router(
    chat.chat_router
)