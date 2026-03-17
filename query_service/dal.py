# from mysql_connector_file import get_conn_to_mysql
import mysql.connector
import json

def get_connection_to_mysql(config:dict):
    cnx = mysql.connector.connect(**config)
    return cnx


# 
query1 = (
    "SELECT entity_id, target_name, priority_level \
    FROM digital_hunter.targets \
    where (priority_level in (1,2) and movement_distance_km > 5);"
          )

query2 = (
    "SELECT signal_type, count(*) as count_signal\
    FROM digital_hunter.intel_signals \
    group by signal_type \
    order by count_signal desc;"
    )

query3 = (
    "SELECT entity_id, count(signal_id) as count_reports \
          FROM digital_hunter.intel_signals \
          where priority_level = 99 \
          group by entity_id order by count_reports desc \
          limit 3;"
          )

query4 = (
    "select distinct(a.entity_id) \
    from ( select entity_id, sum(distance_from_last) as DailyDistans \
    FROM digital_hunter.intel_signals \
    where (hour(timestamp) >= 8 and hour(timestamp) < 20) \
    group by entity_id \
    having DailyDistans = 0 \
    union all \
    select entity_id, sum(distance_from_last) as NightDistans \
    FROM digital_hunter.intel_signals \
    where (hour(timestamp) >= 20 or hour(timestamp) < 8) \
    group by entity_id \
    having NightDistans > 10) as a\
    "
)



# שאלה 1
def quality_goal_shift_alert(cnx):
    try:
        cursor  = cnx.cursor()

        query = (
        "SELECT entity_id, target_name, priority_level \
        FROM digital_hunter.targets \
        where (priority_level in (1,2) and movement_distance_km > 5);"
            )

        cursor.execute(query)
        deta = cursor.fetchall()
        cursor.close()
        return str(deta)
    except Exception as e:
        return str(e)

    

# 2 שאלה 
def Analysis_of_collection_sources(cnx):
    try:
        cursor  = cnx.cursor()

        query =  (
    "SELECT signal_type, count(*) as count_signal\
    FROM digital_hunter.intel_signals \
    group by signal_type \
    order by count_signal desc;"
    )

        cursor.execute(query)
        deta = cursor.fetchall()
        cursor.close()
        return str(deta)
    except Exception as e:
        return str(e)

# 3 שאלה 
def Finding_news_sources(cnx):
    try:
        cursor  = cnx.cursor()

        query = (
    "SELECT entity_id, count(signal_id) as count_reports \
          FROM digital_hunter.intel_signals \
          where priority_level = 99 \
          group by entity_id order by count_reports desc \
          limit 3;"
          )

        cursor.execute(query)
        deta = cursor.fetchall()
        cursor.close()
        return str(deta)
    except Exception as e:
        return str(e)

#4  שאלה 
def Identifying_awakened_sleeping_cells(cnx):
    try:
        cursor  = cnx.cursor()

        query =  (
    "select distinct(a.entity_id)\
    from ( select entity_id, sum(distance_from_last) as DailyDistans\
    FROM digital_hunter.intel_signals\
    where (hour(timestamp) >= 8 and hour(timestamp) < 20)\
    group by entity_id\
    having DailyDistans = 0\
    union all\
    select entity_id, sum(distance_from_last) as NightDistans\
    FROM digital_hunter.intel_signals\
    where (hour(timestamp) >= 20 or hour(timestamp) < 8)\
    group by entity_id\
    having NightDistans > 10) as a\
    "
)

        cursor.execute(query)
        deta = cursor.fetchall()
        cursor.close()
        return str(deta)
    except Exception as e:
        return str(e)
    
# #5 שאלה 
def Visualization_of_a_target_trajectory(cnx, entity_id):
    try:
        cursor  = cnx.cursor()

        cursor.execute(
            "SELECT * FROM digital_hunter.intel_signals" \
            "WHERE entity_id LIKE %s", (entity_id,))
        deta = cursor.fetchall()
        cursor.close()
        return str(deta)
    except Exception as e:
        return str(e)


