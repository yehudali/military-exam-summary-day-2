from dal import *

import uvicorn
from fastapi import FastAPI
app = FastAPI()


config = {
  "host": "mysql",
  "port": 3306,
  "user": "root",
  "password": "root",
  "database": "digital_hunter"
}

cnx = get_connection_to_mysql(config)

@app.get("/")
def root():
    a = "a"
    b = "b" + a
    return {"hello world": b}

@app.get("/1")
def quality_goal_shift_alert_1():
    data = quality_goal_shift_alert(cnx)
    return data

@app.get("/2")
def Analysis_of_collection_sources_2():
    data = Analysis_of_collection_sources(cnx)
    return data

@app.get("/3")
def Finding_news_sources_3():
    data = Finding_news_sources(cnx)
    return data



@app.get("/4")
def Identifying_awakened_sleeping_cells_4():
    data = Identifying_awakened_sleeping_cells(cnx)
    return data

@app.get("/5")
def Visualization_of_a_target_trajectory_5(entity_id:str):
    data = Visualization_of_a_target_trajectory(cnx, entity_id)
    return data




if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)