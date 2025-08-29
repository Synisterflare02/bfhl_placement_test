from fastapi import FastAPI, Request
from pydantic import BaseModel
from typing import List
import re

app = FastAPI()

class DataInput(BaseModel):
    data: List[str]

@app.post("/bfhl")
async def process_data(payload: DataInput):
    try:
        data = payload.data
        even_numbers = []
        odd_numbers = []
        alphabets = []
        special_characters = []
        total_sum = 0
        for item in data:
            if item.isdigit():
                num = int(item)
                total_sum += num
                if num % 2 == 0:
                    even_numbers.append(str(item))
                else:
                    odd_numbers.append(str(item))
            elif item.isalpha():
                alphabets.append(item.upper())
            else:
                special_characters.append(item)

        # Reverse alphabet string with alternating caps
        joined = ''.join(alphabets)[::-1]
        alt_caps = ''.join(
            c.upper() if i % 2 == 0 else c.lower()
            for i, c in enumerate(joined)
        )

        response = {
            "is_success": True,
            "user_id": "arvindhan_krishnamurthy_26032004",  # lowercase full name and DOB
            "email": "arvindraju264@email.com",
            "roll_number": "22BEC1026",
            "odd_numbers": odd_numbers,
            "even_numbers": even_numbers,
            "alphabets": alphabets,
            "special_characters": special_characters,
            "sum": str(total_sum),
            "concat_string": alt_caps
        }
        return response
    except Exception as e:
        return {"is_success": False, "error": str(e)}
