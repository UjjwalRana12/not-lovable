from langchain.chat_models import init_chat_model
from config.config import Config
from pydantic import BaseModel, Field
from prompts import *
from states import *

import os 
os.environ["OPENAI_API_KEY"] = Config.OPENAI_API_KEY

model = init_chat_model("gpt-4o-mini", model_provider="openai")


user_prompt = "create a basic calculator app"

prompt = planner_prompt(user_prompt)


formatted_prompt = prompt.format(user_prompt=user_prompt)

res = model.with_structured_output(Plan).invoke(formatted_prompt)
print(res)