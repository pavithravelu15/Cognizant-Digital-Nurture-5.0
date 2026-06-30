class Singleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            print("Creating a new object")
            cls._instance = super().__new__(cls)
        return cls._instance


obj1 = Singleton()
obj2 = Singleton()

print("Object 1 ID:", id(obj1))
print("Object 2 ID:", id(obj2))

if obj1 is obj2:
    print("Both objects are the same (Singleton)")