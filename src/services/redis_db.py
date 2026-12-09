import redis

class RedisService:
    def __init__(self):
        self.connect  = redis.Redis(
            host="localhost",
            port=6379,
            db=0,
            decode_responses=True
        )


    def get_redis_client(self):
        if self.connect .ping():
            print("Redis подключен")
        else:
            print("Redis не работает")


    def get_redis_key(self, key):
        return self.connect.get(key)


    def set_redis_key(self, key, value):
        self.connect.set(key, value)


    def del_redis_key(self, key):
        self.connect.delete(key)