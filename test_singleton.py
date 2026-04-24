from app.config import get_settings

print("--- Calling get_settings() three times ---")


s1 = get_settings()

s2 = get_settings()

s3 = get_settings()


print()
print("Are s1 and s2 the same object?", s1 is s2)
print("Are s2 and s3 the same object?", s2 is s3)
print("s1 memory address:", id(s1))
print("s2 memory address:", id(s2))
print("s3 memory address:", id(s3))