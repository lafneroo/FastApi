import redis

r = redis.Redis(
    host="localhost",
    port=6379,
    db=0,
    decode_responses=True
)

def get_redis_client():
    if r.ping():
        print("Redis подключен")
    else:
        print("Redis не работает")
    return r