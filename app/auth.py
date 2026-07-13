import os

from fastapi import Header, HTTPException, status

# Render'da Environment Variables bo'limiga ADMIN_API_KEY qo'shing.
# Agar o'rnatilmasa, yozish amallari HAR KIMGA ochiq bo'lib qoladi (faqat test uchun!).
ADMIN_API_KEY = os.getenv("ADMIN_API_KEY")


async def verify_api_key(x_api_key: str = Header(default=None)):
    """POST/PUT/DELETE so'rovlar uchun himoya. Header: X-API-Key: <kalit>"""
    if ADMIN_API_KEY is None:
        # Kalit sozlanmagan bo'lsa, ishlab chiqish rejimi deb hisoblab ruxsat beramiz.
        return True
    if x_api_key != ADMIN_API_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Noto'g'ri yoki yo'q API kalit (X-API-Key header talab qilinadi)",
        )
    return True
