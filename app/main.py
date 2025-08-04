from fastapi import FastAPI, Query, Depends # Query для ограничения числа
from datetime import date
from datetime import datetime, timedelta
from typing import Optional # Чтобы задавать опциональные параметры
from pydantic import BaseModel, Field

from app.bookings.router import router as router_bookings # подключение внешнего роутера бронирований


app = FastAPI() # app название приложения
# Запуск uvicorn app.main:app app - название приложения
app.include_router(router_bookings) # подключение внешнего роутера бронирований
# Схемы - POST, Аргументы - GET

# today = date.today() 
# tommorow = date.today() + timedelta(days=3)

# class HotelsSearchArgs:
#     def __init__(self, 
#                  location: str, 
#                  date_from: Optional[date] = today,  
#                  date_to: Optional[date] = tommorow, 
#                  has_spa: Optional[bool] = None, 
#                  stars: Optional[int] = Query(None, ge=1, le=5)):
#         self.location = location
#         self.date_to = date_to
#         self.date_from = date_from
#         self.has_spa = has_spa
#         self.stars = stars


# class SHotel(BaseModel):
#     location: str
#     date_from: date
#     date_to: date
#     stars: int = Field(default=1, ge=1, le=5)
#     has_spa: bool = Field(default=False)

# Можно передать response_model=list[SHotel] чтобы сервер понял как возвращаются данные
# Также можно передать вот так -> list[SHotel] в конце функции после ()
# search_args: HotelsSearchArgs = Depends() чтобы использовать экземпляр класса Аргументов (HotelsSearchArgs) в функции
# @app.get("/hotels") # в {} передаются переменные
# def get_hotels(search_args: HotelsSearchArgs = Depends()) -> list[SHotel]: 
#     hotels = [{
#         "location": search_args.location,
#         "date_to": search_args.date_to,
#         "date_from": search_args.date_from,
#         "has_spa": search_args.has_spa,
#         "stars": search_args.stars,
#     }]
#     return hotels

# @app.post("/booking")
# def add_booking(booking: SBooking): # Передаём экземпляр схемы запроса бронирования
#     pass

